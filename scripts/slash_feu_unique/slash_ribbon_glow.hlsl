// Custom node du halo M_VFXC_SlashRibbonGlow (additif). Entrées utilisées : UV (V inversé), T, ArcFrac, N (PixelNormalWS),
// Cv (CameraVectorWS), EdgeFade, GlowIntensity. Les autres entrées héritées de la copie de M_VFXC_SlashRibbon sont ignorées.
// Couleur (250,90,30)/255 linéarisée (pow 2,2) comme les rampes cel ; émissif branché directement (pas de pow/boost en sortie).
float u = UV.x; float s = 1.0 - UV.y;
if (u > ArcFrac) return float4(0, 0, 0, 0);
u = u / max(ArcFrac, 0.05);
float rv = pow(saturate((T - 0.02) / 0.11), 1.5);
if (rv <= 0.0 || u > rv) return float4(0, 0, 0, 0);
float a1 = saturate((T - 0.03) / 0.06); a1 = a1 * a1 * (3 - 2 * a1);
float a2 = saturate((T - 0.13) / 0.08); a2 = a2 * a2 * (3 - 2 * a2);
float heat = 0.30 * a1 * (1 - a2);
float ef = saturate((T - 0.30 - u * 0.06) / 0.20) * 1.15;
float m = (s < VB ? sin(3.14159265 * saturate(s / VB)) : 0.0) * (1 - saturate(ef * 1.3)) * (0.35 + 2.0 * heat);
float edge = lerp(1.0, saturate(abs(dot(normalize(N), normalize(Cv))) * 4.0), EdgeFade);
float3 c = pow(float3(250, 90, 30) / 255.0, 2.2);
return float4(c * GlowIntensity * m * edge, 1);
