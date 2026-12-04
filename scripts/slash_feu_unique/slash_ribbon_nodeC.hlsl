struct FnC {
  float ss(float a, float b, float x) { float t = saturate((x - a) / (b - a)); return t * t * (3 - 2 * t); }
  float3 rampc(float I) {
    float3 c = float3(142, 30, 18);
    if (I >= 0.30) c = float3(216, 62, 22);
    if (I >= 0.46) c = float3(246, 98, 28);
    if (I >= 0.60) c = float3(250, 134, 42);
    if (I >= 0.74) c = float3(252, 171, 62);
    if (I >= 0.88) c = float3(255, 211, 102);
    if (I >= 0.97) c = float3(255, 240, 168);
    return c / 255.0;
  }
};
FnC G;
const float3 OUTL = float3(94, 14, 8) / 255.0;
float u = UV.x; float s = 1.0 - UV.y;
if (u > ArcFrac) return float4(0, 0, 0, 0);
u = u / max(ArcFrac, 0.05);
float rv = pow(saturate((T - 0.02) / 0.11), 1.5);
if (rv <= 0.0 || u > rv) return float4(0, 0, 0, 0);
float urel = u / rv;
float ht = 0.30 * G.ss(0.03, 0.09, T) * (1 - G.ss(0.13, 0.21, T));
float ef = saturate((T - 0.30 - u * 0.06) / 0.20) * 1.15;
if (s < VB) {
  if (BodyOn < 0.5) return float4(0, 0, 0, 0);
  float r = 0.55 + 0.45 * (s / VB);
  float w = 0.40 * pow(saturate((1 - urel) / 0.35), 0.85) * (0.12 + 0.88 * pow(saturate(urel / 0.28), 0.9));
  float v = (r - (1.0 - w)) / max(w, 1e-4);
  float st = Streaks.SampleLevel(StreaksSampler, float2(u * 1.6 - T * 2.2, saturate(v)), 0).r;
  float en = Erode.SampleLevel(ErodeSampler, float2(u * 3.0 + 0.1 * T, v * 0.4 + r * 0.6), 0).r;
  float edn = 0.10 * (en - 0.5);
  float keep = 0.75 * st + 0.25 * en + 0.25 * (1 - saturate(v));
  if (!((v + edn > 0) && (v - edn < 1) && keep > ef)) return float4(0, 0, 0, 0);
  float I = 0.76 - 0.40 * saturate(v) + 0.10 * urel + 0.30 * st + 0.08 * (en - 0.5);
  I = min(I, 0.93 + ht);
  I = max(I, 0.89 * (st > 0.45 ? 1 : 0));
  I = I + ht - 0.45 * saturate(ef * 1.6) * (1 - st);
  float3 col = G.rampc(saturate(I));
  bool eroE = (keep < ef + 0.04) && (ef > 0.01) && (st < 0.3);
  bool rim = v < 0.3 ? false : ((1 - (v - edn)) * w < 0.012);
  float prof0 = G.ss(0.10, 0.30, urel) * saturate((1 - urel) / 0.10);
  if (eroE || (rim && prof0 < 0.05)) col = OUTL;
  return float4(col, 1);
}
float h = (s - VB) / (1.0 - VB);
float prof = G.ss(0.10, 0.30, urel) * saturate((1 - urel) / 0.10) * saturate(rv * 1.4);
if (prof < 0.024) return float4(0, 0, 0, 0);
float hh = h / prof;
if (hh > 1.0) return float4(0, 0, 0, 0);
float tf = floor(T * 12.0) / 12.0;
float fi = fmod(floor(T * 12.0) + RunOff, 32.0);
float lu = frac(u * Tile + RunSh - tf * 0.35);
float lv = clamp(hh * VScale, 0.5 / 64.0, 63.5 / 64.0);
float col4 = fmod(fi, 4.0); float row8 = floor(fi / 4.0);
float d = Spread / 1024.0 * (1.0 - 0.7 * hh);
float3 sA = Flame.SampleLevel(FlameSampler, float2((col4 + lu) / 4.0, (row8 + lv) / 8.0), 0).rgb;
float3 sB = Flame.SampleLevel(FlameSampler, float2((col4 + frac(lu + d)) / 4.0, (row8 + lv) / 8.0), 0).rgb;
float3 sC = Flame.SampleLevel(FlameSampler, float2((col4 + frac(lu - d)) / 4.0, (row8 + lv) / 8.0), 0).rgb;
float D = dot(max(sA, max(sB, sC)), SimMask);
float thr = Thr + TipTaper * hh * hh;
if (!(D > thr && (0.8 * D + 0.3 * (1 - hh)) > ef * 1.7)) return float4(0, 0, 0, 0);
if (D < thr + 0.05) return float4(OUTL, 1);
float Iw = 0.30 + 0.66 * saturate((D - thr - 0.05) / 0.6) + Di + ht * 0.8 - 0.35 * saturate(ef * 1.3);
return float4(G.rampc(saturate(Iw)), 1);
