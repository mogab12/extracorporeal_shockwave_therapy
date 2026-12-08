// Protótipo ESWT de bancada (PMR3540 EPUSP): um disparo por toque no botão
// Hardware: meia-ponte assimétrica com 2x IRL1404 + driver IRS2110 (pino a pino com IR2110),
//           banco 4 x 4700 uF / 35 V carregado por fonte 24 V através de 33 ohm 10 W,
//           bobina 200 espiras AWG 18 (~0,3 ohm), projétil de aço Ø10 x 25 mm.
// Placa: ver 2_projeto_eletronico/placa_trilhas_eswt.pdf (conector J6 -> pinos abaixo).
// Fluxo de um disparo: botão -> checa travas (12 V do driver, V_bus, intervalo) -> SD em LOW ->
//   HIN/LIN em HIGH por t_pulso (2 a 6,5 ms, pelo potenciômetro) -> LOW -> SD em HIGH ->
//   mede velocidade (2 sensores TCRT5000 a 20 mm), queda de V_bus e o pico do piezo -> imprime no Serial.
// Arduino Uno/Nano (ATmega328P, 16 MHz)
// Monitor Serial a 115200 baud. Para ver a curva do piezo no Serial Plotter, mude MODO_PLOTTER para true.

// ---------- pinos ----------
const uint8_t PIN_TCRT_A = 2;    // sensor a 60 mm (INT0)
const uint8_t PIN_TCRT_B = 3;    // sensor a 80 mm (INT1)
const uint8_t PIN_BOTAO  = 4;    // botão da peça de mão, ligado ao GND
const uint8_t PIN_SD     = 8;    // IRS2110 SD (pino 11): HIGH = driver desligado; pull-up de 10k na placa
const uint8_t PIN_PULSO  = 9;    // HIN e LIN juntos (PB1)
const uint8_t PIN_LED    = 13;   // aceso = pronto para disparar
const uint8_t PIN_POT    = A0;   // duração do pulso
const uint8_t PIN_VBUS   = A1;   // divisor 47k/10k do barramento
const uint8_t PIN_PIEZO  = A2;
const uint8_t PIN_12V    = A3;   // divisor 47k/10k do 12 V do driver (depois da emergência)

// ---------- ajustes ----------
const bool     MODO_PLOTTER     = false;   // true: só a curva do piezo, para o Serial Plotter
const bool     USAR_SENSORES    = true;    // false enquanto os TCRT não estiverem montados
const bool     MODO_BARREIRA    = false;   // true se os TCRT estiverem frente a frente (feixe cortado)
const uint16_t PULSO_MIN_US     = 2000;
const uint16_t PULSO_MAX_US     = 6500;    // acima disso a corrente ainda passa do centro e freia o projétil
const float    DIVISOR          = (47.0 + 10.0) / 10.0;
const float    VBUS_MIN         = 22.0;    // só dispara com o banco carregado
const float    V12_MIN          = 10.5;    // emergência apertada derruba o 12 V
const uint32_t ESPERA_MS        = 3000;    // intervalo mínimo entre disparos
const float    DIST_SENSORES_M  = 0.020;   // 60 -> 80 mm
const float    VOO_M            = 0.070;   // da frente do projétil em repouso até o transmissor
const float    MASSA_KG         = 0.0154;  // projétil de aço Ø10 x 25 mm (7,85 g/cm³)
const float    C_BANCO_F        = 4 * 4700e-6;

// ---------- estado ----------
volatile uint32_t tA = 0, tB = 0;
const uint8_t  N_BINS = 250;
uint16_t piezo[N_BINS];
uint32_t ultimoDisparo = 0;
uint16_t nDisparo = 0;
bool     botaoAntes = false;  // se o botão estiver apertado ao ligar, exige soltar antes

void isrA() { if (!tA) tA = micros(); }
void isrB() { if (!tB) tB = micros(); }

float lerTensao(uint8_t pino) {
  uint16_t s = 0;
  for (uint8_t i = 0; i < 4; i++) s += analogRead(pino);
  return s / 4.0 * 5.0 / 1023.0 * DIVISOR;
}

uint16_t lerPulso() {
  uint32_t t = map(analogRead(PIN_POT), 0, 1023, PULSO_MIN_US, PULSO_MAX_US);
  t = (t + 50) / 100 * 100;                       // passos de 0,1 ms
  return constrain(t, PULSO_MIN_US, PULSO_MAX_US);
}

void setup() {
  // primeiro de tudo: driver desligado e pulso em zero
  digitalWrite(PIN_SD, HIGH);  pinMode(PIN_SD, OUTPUT);
  digitalWrite(PIN_PULSO, LOW); pinMode(PIN_PULSO, OUTPUT);
  pinMode(PIN_LED, OUTPUT);
  pinMode(PIN_BOTAO, INPUT_PULLUP);
  pinMode(PIN_TCRT_A, INPUT);
  pinMode(PIN_TCRT_B, INPUT);
  ADCSRA = (ADCSRA & ~0x07) | 0x04;               // ADC com prescaler 16: ~16 µs por leitura
  Serial.begin(115200);
  if (!MODO_PLOTTER) {
    Serial.println(F("Prototipo ESWT pronto. Gire o potenciometro e aperte o botao."));
  }
}

// devolve o motivo de bloqueio, ou nullptr se pode disparar
const __FlashStringHelper* bloqueio(float vbus, float v12) {
  if (v12 < V12_MIN)                         return F("emergencia apertada ou sem 12 V no driver");
  if (vbus < VBUS_MIN)                       return F("banco carregando");
  if (millis() - ultimoDisparo < ESPERA_MS)  return F("intervalo entre disparos");
  return nullptr;
}

bool botaoApertado() {
  static uint32_t tMud = 0;
  static bool estavel = true, ultimo = true;      // true = solto
  bool agora = digitalRead(PIN_BOTAO);
  if (agora != ultimo) { ultimo = agora; tMud = millis(); }
  if (millis() - tMud > 30) estavel = ultimo;
  bool borda = (!estavel && botaoAntes);          // borda de descida, estável por 30 ms
  botaoAntes = estavel;
  return borda;
}

void disparar(uint16_t pulsoUs, float vAntes) {
  int modo = MODO_BARREIRA ? RISING : FALLING;
  tA = tB = 0;
  if (USAR_SENSORES) {
    attachInterrupt(digitalPinToInterrupt(PIN_TCRT_A), isrA, modo);
    attachInterrupt(digitalPinToInterrupt(PIN_TCRT_B), isrB, modo);
  }
  digitalWrite(PIN_SD, LOW);                      // habilita o driver
  delayMicroseconds(200);
  uint32_t t0 = micros();
  PORTB |= _BV(PB1);                              // S1 e S2 ligam: +V_bus na bobina
  while (micros() - t0 < pulsoUs) { }
  PORTB &= ~_BV(PB1);                             // desligam: a corrente volta ao banco pelos diodos
  uint32_t tFim = micros();
  float vDepois = lerTensao(PIN_VBUS);
  delay(2);
  digitalWrite(PIN_SD, HIGH);                     // driver desligado de novo

  // janela do piezo: começa quando o projétil passa no sensor A
  uint16_t binUs = 600;
  uint32_t tIni = tFim;
  if (USAR_SENSORES) {
    while (!tA && micros() - tFim < 200000UL) { }
    if (tA) { tIni = tA; binUs = 200; }
  }
  uint16_t pico = 0; uint8_t iPico = 0;
  for (uint8_t i = 0; i < N_BINS; i++) {
    uint32_t fimBin = tIni + (uint32_t)(i + 1) * binUs;
    uint16_t m = 0;
    while ((int32_t)(micros() - fimBin) < 0) { uint16_t a = analogRead(PIN_PIEZO); if (a > m) m = a; }
    piezo[i] = m;
    if (m > pico) { pico = m; iPico = i; }
  }
  detachInterrupt(digitalPinToInterrupt(PIN_TCRT_A));
  detachInterrupt(digitalPinToInterrupt(PIN_TCRT_B));

  float tImpMs = ((tIni - t0) + (uint32_t)iPico * binUs + binUs / 2) / 1000.0;
  float v = 0;
  if (tA && tB && tB > tA) v = DIST_SENSORES_M / ((tB - tA) * 1e-6);
  float eCap = 0.5 * C_BANCO_F * (vAntes * vAntes - vDepois * vDepois);
  nDisparo++;

  if (MODO_PLOTTER) {
    for (uint8_t i = 0; i < N_BINS; i++) { Serial.print(F("piezo:")); Serial.println(piezo[i]); }
    return;
  }
  Serial.print(F("Disparo #")); Serial.print(nDisparo);
  Serial.print(F(" | pulso ")); Serial.print(pulsoUs / 1000.0, 1); Serial.print(F(" ms"));
  Serial.print(F(" | V_bus ")); Serial.print(vAntes, 1); Serial.print(F(" -> ")); Serial.print(vDepois, 1); Serial.print(F(" V"));
  Serial.print(F(" | E_banco ")); Serial.print(eCap, 2); Serial.println(F(" J"));
  if (v > 0) {
    float eCin = 0.5 * MASSA_KG * v * v;
    Serial.print(F("   v ")); Serial.print(v, 2); Serial.print(F(" m/s | E_cin ")); Serial.print(eCin * 1000, 0);
    Serial.print(F(" mJ | eficiencia ")); Serial.print(eCap > 0 ? 100 * eCin / eCap : 0, 1); Serial.println(F(" %"));
  } else if (USAR_SENSORES) {
    Serial.println(F("   sensores nao viram o projetil: confira alinhamento ou use MODO_BARREIRA"));
  }
  Serial.print(F("   piezo pico ")); Serial.print(pico); Serial.print(F(" em ")); Serial.print(tImpMs, 1);
  Serial.print(F(" ms | v media no voo ~")); Serial.print(VOO_M / (tImpMs / 1000.0), 2); Serial.println(F(" m/s"));
}

void loop() {
  float vbus = lerTensao(PIN_VBUS);
  float v12  = lerTensao(PIN_12V);
  uint16_t pulso = lerPulso();
  const __FlashStringHelper* motivo = bloqueio(vbus, v12);
  digitalWrite(PIN_LED, motivo == nullptr);

  static const __FlashStringHelper* motivoAntes = (const __FlashStringHelper*)1;
  static uint16_t pulsoAntes = 0;
  if (!MODO_PLOTTER && (motivo != motivoAntes || pulso != pulsoAntes)) {
    Serial.print(F("pulso ")); Serial.print(pulso / 1000.0, 1); Serial.print(F(" ms | V_bus ")); Serial.print(vbus, 1);
    Serial.print(F(" V | ")); Serial.println(motivo ? motivo : F("PRONTO"));
    motivoAntes = motivo; pulsoAntes = pulso;
  }

  if (botaoApertado() && motivo == nullptr) {
    disparar(pulso, vbus);
    ultimoDisparo = millis();
  }
}
