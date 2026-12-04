// ===== Custom node A : "SlashArc" (M_VFXC_SlashArc) =====
// Sortie float4 (Output Type CMOT Float 4) : rgb = couleur 0..1, a = masque.
// Entrées : UV(float2, TexCoord0) ; T(float, s, 0..0.6) ; RunSh(float 0..1) ; RunOff(float 0..31)
//           Streaks, Erode, Flame (Texture Object, wrap) -> HLSL fournit StreaksSampler, ErodeSampler, FlameSampler
//           ArcFrac (float, brief 4 : DynParam.w = User.ArcAngle / 285 ; copie avant brief 4 : M_VFXC_SlashArc_b3)
struct FnA {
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
  float2 atlasUV(float lu, float lv, float fi) {
    float col = fmod(fi, 4.0); float row = floor(fi / 4.0);
    lv = clamp(lv, 0.5 / 64.0, 63.5 / 64.0);
    return float2((col + frac(lu)) / 4.0, (row + lv) / 8.0);
  }
};
FnA F;
const float3 OUTL = float3(94, 14, 8) / 255.0;
float u = UV.x;
if (u > ArcFrac) return float4(0, 0, 0, 0);  // brief 4 : ArcAngle
u = u / max(ArcFrac, 0.05);
float r = 0.55 + 0.65 * (1.0 - UV.y);
float rv = pow(saturate((T - 0.02) / 0.11), 1.5);
if (rv <= 0.0 || u > rv) return float4(0, 0, 0, 0);
float ht = 0.30 * F.ss(0.03, 0.09, T) * (1 - F.ss(0.13, 0.21, T));
float urel = u / rv;
float w = 0.40 * pow(saturate((1 - urel) / 0.35), 0.85) * (0.12 + 0.88 * pow(saturate(urel / 0.28), 0.9));
float v = (r - (1.0 - w)) / max(w, 1e-4);
float st = Streaks.SampleLevel(StreaksSampler, float2(u * 1.6 - T * 2.2, saturate(v)), 0).r;
float en = Erode.SampleLevel(ErodeSampler, float2(u * 3.0 + 0.1 * T, v * 0.4 + r * 0.6), 0).r;
float edn = 0.10 * (en - 0.5);
bool inBand = (v + edn > 0) && (v - edn < 1);
float hc = 0.42 * F.ss(0.32, 0.55, urel) * saturate((1 - urel) / 0.10) * 0.4;
float yc = (r - 1.0) / max(hc, 1e-4);
float tf = floor(T * 12.0) / 12.0;
float fi = fmod(floor(T * 12.0) + RunOff, 32.0);
float Dp = Flame.SampleLevel(FlameSampler, F.atlasUV(u * 1.2 + RunSh - tf * 0.35, yc, fi), 0).b;
float flick = 0.04 * sin(T * 40 + u * 20);
bool inCrown = (yc > -0.05) && (yc < 1) && (Dp > 0.32 + flick) && (hc > 0.01);
float ef = saturate((T - 0.30 - u * 0.06) / 0.20) * 1.15;
float keep = 0.75 * st + 0.25 * en + 0.25 * (1 - saturate(v));
bool ok = keep > ef;
if (!((inBand || inCrown) && ok)) return float4(0, 0, 0, 0);
float I = 0.76 - 0.40 * saturate(v) + 0.10 * urel + 0.30 * st + 0.08 * (en - 0.5);
I = min(I, 0.93 + ht);
I = max(I, 0.89 * (st > 0.45 ? 1 : 0));
I = I + ht - 0.45 * saturate(ef * 1.6) * (1 - st);
float3 col = F.rampc(saturate(I));
if (inCrown && !inBand) col = F.rampc(saturate(0.50 + 0.28 * saturate((Dp - 0.28) / 0.6) + ht * 0.8 - 0.25 * saturate(ef)));
bool rim = inBand && v > 0.3 && (1 - (v - edn)) * w < 0.012;
bool eroE = (keep < ef + 0.04) && (ef > 0.01) && (st < 0.3);
bool crE = inCrown && !inBand && Dp < 0.37 + flick;
if (rim || eroE || crE) col = OUTL;
return float4(col, 1);
// ===== FIN (le node B, pour les murs, arrivera au brief 2) =====

// ===== Custom node B : "SlashFlame" (M_VFXC_SlashFlame, murs de flammes) =====
// Sortie float4 : rgb = couleur 0..1 (sRGB, linéarisée ensuite par pow(rgb, ColorGamma)), a = masque.
// Entrées : UV (float2, V inversé avant l'entrée) ; T ; RunSh ; RunOff ; Flame (Texture Object, T_SlashFlameAtlas) ;
//           SimMask (float3, choisit la simulation R/G/B) ; Tile (float) ; Di (float, décalage d'intensité)
//           ArcFrac (float, brief 4 : DynParam.w = User.ArcAngle / 285 ; copie avant brief 4 : M_VFXC_SlashFlame_b3)
struct FnB {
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
FnB G;
float u = UV.x;
if (u > ArcFrac) return float4(0, 0, 0, 0);  // brief 4 : ArcAngle
u = u / max(ArcFrac, 0.05); float h = 1.0 - UV.y;
float rv = pow(saturate((T - 0.02) / 0.11), 1.5);
if (rv <= 0.0 || u > rv) return float4(0, 0, 0, 0);
float urel = u / rv;
float prof = G.ss(0.32, 0.55, urel) * saturate((1 - urel) / 0.10) * saturate(rv * 1.4);  // brief 2c : les murs grandissent avec le tracé
if (prof < 0.024) return float4(0, 0, 0, 0);
float hh = h / prof;
if (hh > 1.0) return float4(0, 0, 0, 0);
float ht = 0.30 * G.ss(0.03, 0.09, T) * (1 - G.ss(0.13, 0.21, T));
float tf = floor(T * 12.0) / 12.0;
float fi = fmod(floor(T * 12.0) + RunOff, 32.0);
float lu = frac(u * Tile + RunSh - tf * 0.35);
// --- Brief 2c : entrée TipTaper (0,25) ; versions précédentes : M_VFXC_SlashFlame_b2 (brief 2), M_VFXC_SlashFlame_b2b (brief 2b) ---
float lv = clamp(hh * VScale, 0.5 / 64.0, 63.5 / 64.0);
float col = fmod(fi, 4.0); float row = floor(fi / 4.0);
float d = Spread / 1024.0 * (1.0 - 0.7 * hh);
float3 sA = Flame.SampleLevel(FlameSampler, float2((col + lu) / 4.0, (row + lv) / 8.0), 0).rgb;
float3 sB = Flame.SampleLevel(FlameSampler, float2((col + frac(lu + d)) / 4.0, (row + lv) / 8.0), 0).rgb;
float3 sC = Flame.SampleLevel(FlameSampler, float2((col + frac(lu - d)) / 4.0, (row + lv) / 8.0), 0).rgb;
float D = dot(max(sA, max(sB, sC)), SimMask);
float thr = Thr + TipTaper * hh * hh;
float ef = saturate((T - 0.30 - u * 0.06) / 0.20) * 1.15;
if (!(D > thr && (0.8 * D + 0.3 * (1 - hh)) > ef * 1.7)) return float4(0, 0, 0, 0);
if (D < thr + 0.05) return float4(94.0 / 255, 14.0 / 255, 8.0 / 255, 1);
float Iw = 0.30 + 0.66 * saturate((D - thr - 0.05) / 0.6) + Di + ht * 0.8 - 0.35 * saturate(ef * 1.3);
return float4(G.rampc(saturate(Iw)), 1);
// ===== FIN node B =====
