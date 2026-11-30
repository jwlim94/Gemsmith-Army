using System;
using System.Collections.Generic;
using UnityEngine;

namespace Gemsmith
{
    [Serializable] public class RegionData { public string k; public float x0, y0, x1, y1; public int cols, rows, baseIndex; }
    [Serializable] public class CellData { public float x, y; public string part; }
    [Serializable] public class FrameData
    {
        public string id, name, tier, style;
        public int cols, rows, w, h, pad;
        public float relief = -1;
        public RegionData[] regions;
        public CellData[] cells;
    }

    // The sword picture. Port of renderArt() from the HTML forge mock-up:
    // blank metal frame + region map + soft edge mask + four tier textures (drawn in ruby, recoloured per gem).
    // Colour and tier flow smoothly between neighbouring cells so the blade reads as one connected crystal.
    public class SwordArt
    {
        public FrameData data;
        public Texture2D output;   // what the player sees
        public Texture2D ring;     // white sticker outline drawn behind the sword
        public int w, h;
        public Vector2[] cellCentre; // cell centres in picture pixels, y down

        Color32[] metal, tex0, tex1, tex2, tex3, outPx;
        byte[] ids; float[] soft, rel;
        public float Relief = .75f; // 0 = gems hide the frame's surface, 1 = frame's light and shade fully on the gems

        static Color32[] ReadTopDown(Texture2D t, int w, int h)
        {
            if (!t.isReadable) throw new Exception("Texture '" + t.name + "' is not readable. Run the menu Gemsmith > Fix art import settings.");
            var src = t.GetPixels32(); var dst = new Color32[w * h];
            for (int y = 0; y < h; y++) Array.Copy(src, (h - 1 - y) * w, dst, y * w, w);   // Unity stores rows bottom-up
            return dst;
        }

        public static SwordArt Load(string folder)
        {
            var json = Resources.Load<TextAsset>(folder + "/frame");
            if (json == null) throw new Exception("Missing " + folder + "/frame.json in Resources");
            var a = new SwordArt { data = JsonUtility.FromJson<FrameData>(json.text) };
            a.w = a.data.w; a.h = a.data.h;
            Texture2D L(string n) { var t = Resources.Load<Texture2D>(folder + "/" + n); if (t == null) throw new Exception("Missing " + folder + "/" + n + ".png"); return t; }
            a.metal = ReadTopDown(L("metal"), a.w, a.h);
            var idPx = ReadTopDown(L("ids"), a.w, a.h); var softPx = ReadTopDown(L("soft"), a.w, a.h);
            a.tex0 = ReadTopDown(L("tex0"), a.w, a.h); a.tex1 = ReadTopDown(L("tex1"), a.w, a.h);
            a.tex2 = ReadTopDown(L("tex2"), a.w, a.h); a.tex3 = ReadTopDown(L("tex3"), a.w, a.h);
            a.ring = L("ring");
            int N = a.w * a.h; a.ids = new byte[N]; a.soft = new float[N];
            for (int p = 0; p < N; p++) { a.ids[p] = idPx[p].r; a.soft[p] = softPx[p].r / 255f; }
            if (a.data.relief < 0) a.Relief = .75f; else a.Relief = a.data.relief;

            // cell centres
            a.cellCentre = new Vector2[a.data.cells.Length];
            foreach (var r in a.data.regions)
                for (int j = 0; j < r.cols * r.rows; j++)
                {
                    int ci = j % r.cols, ri = j / r.cols;
                    a.cellCentre[r.baseIndex + j] = new Vector2(r.x0 + (ci + .5f) / r.cols * (r.x1 - r.x0), r.y0 + (ri + .5f) / r.rows * (r.y1 - r.y0));
                }

            // relief: how much lighter/darker the blank frame is at each gem pixel than that area's usual brightness (70th percentile)
            int NR = a.data.regions.Length; var hist = new int[NR + 1, 256]; var cnt = new int[NR + 1];
            for (int p = 0; p < N; p++) { int id = a.ids[p]; if (id > 0 && id <= NR) { hist[id, Lum(a.metal[p])]++; cnt[id]++; } }
            var refv = new float[NR + 1];
            for (int id = 1; id <= NR; id++) { int c = 0; refv[id] = 200; for (int i = 0; i < 256; i++) { c += hist[id, i]; if (c >= cnt[id] * .7f) { refv[id] = Mathf.Max(40, i); break; } } }
            a.rel = new float[N];
            for (int p = 0; p < N; p++) { int id = a.ids[p]; a.rel[p] = (id > 0 && id <= NR) ? Mathf.Clamp((a.metal[p].r + a.metal[p].g + a.metal[p].b) / 3f / refv[id], .45f, 1.25f) : 1f; }

            a.outPx = new Color32[N];
            a.output = new Texture2D(a.w, a.h, TextureFormat.RGBA32, false) { filterMode = FilterMode.Bilinear, wrapMode = TextureWrapMode.Clamp, name = a.data.id };
            return a;
        }

        static int Lum(Color32 c) => Mathf.Clamp(Mathf.RoundToInt((c.r + c.g + c.b) / 3f), 0, 255);
        static float Sm(float t) => t * t * (3 - 2 * t);

        static void Recol(float r, float g, float b, GemDef q, out float R, out float G, out float B)
        {
            if (!q.recolour) { R = r; G = g; B = b; return; }
            float mx = Mathf.Max(r, Mathf.Max(g, b)), mn = Mathf.Min(r, Mathf.Min(g, b));
            float s = mx > 0 ? Mathf.Min(1, (mx - mn) / mx * q.s) : 0, v = Mathf.Min(255, 255 * Mathf.Pow(mx / 255f, q.g) * q.v), c = v * s, hh = q.h / 60f;
            float x = c * (1 - Mathf.Abs(hh % 2 - 1)), m = v - c, R1 = 0, G1 = 0, B1 = 0;
            if (hh < 1) { R1 = c; G1 = x; } else if (hh < 2) { R1 = x; G1 = c; } else if (hh < 3) { G1 = c; B1 = x; } else if (hh < 4) { G1 = x; B1 = c; } else if (hh < 5) { R1 = x; B1 = c; } else { R1 = c; B1 = x; }
            R = R1 + m; G = G1 + m; B = B1 + m;
        }

        Color32 TexAt(int t, int p) => t == 0 ? tex0[p] : t == 1 ? tex1[p] : t == 2 ? tex2[p] : tex3[p];

        public void Render(GemItem[] assign)
        {
            var regs = data.regions; int[] J = new int[4]; float[] Wt = new float[4];
            for (int y = 0; y < h; y++)
                for (int x = 0; x < w; x++)
                {
                    int p = y * w + x, id = ids[p];
                    Color32 K = metal[p]; float r = K.r, g = K.g, b = K.b, k = soft[p];
                    if (id > 0 && id <= regs.Length && k > 0)
                    {
                        var rg = regs[id - 1];
                        float u = (x - rg.x0) / (rg.x1 - rg.x0) * rg.cols - .5f, v = (y - rg.y0) / (rg.y1 - rg.y0) * rg.rows - .5f;
                        int c0 = Mathf.FloorToInt(u), r0 = Mathf.FloorToInt(v);
                        float fx = Sm(Mathf.Clamp01(u - c0)), fy = Sm(Mathf.Clamp01(v - r0));
                        int cl(int cc) => Mathf.Clamp(cc, 0, rg.cols - 1); int rl(int rr) => Mathf.Clamp(rr, 0, rg.rows - 1);
                        J[0] = rg.baseIndex + rl(r0) * rg.cols + cl(c0); J[1] = rg.baseIndex + rl(r0) * rg.cols + cl(c0 + 1);
                        J[2] = rg.baseIndex + rl(r0 + 1) * rg.cols + cl(c0); J[3] = rg.baseIndex + rl(r0 + 1) * rg.cols + cl(c0 + 1);
                        Wt[0] = (1 - fx) * (1 - fy); Wt[1] = fx * (1 - fy); Wt[2] = (1 - fx) * fy; Wt[3] = fx * fy;

                        float fw = 0, ts = 0;
                        for (int q = 0; q < 4; q++) { var a = assign[J[q]]; if (a != null) { fw += Wt[q]; ts += Wt[q] * a.tier; } }
                        float R0 = 0, G0 = 0, B0 = 0;
                        if (fw > 0)
                        {
                            float Lv = ts / fw; int t0 = Mathf.Min(3, Mathf.FloorToInt(Lv)), t1 = Mathf.Min(3, t0 + 1); float f = Lv - t0;
                            Color32 A = TexAt(t0, p), Bc = TexAt(t1, p);
                            float tr = A.r + (Bc.r - A.r) * f, tg = A.g + (Bc.g - A.g) * f, tb = A.b + (Bc.b - A.b) * f;
                            for (int q = 0; q < 4; q++)
                            {
                                var a = assign[J[q]]; if (a == null || Wt[q] <= 0) continue;
                                Recol(tr, tg, tb, a.gem, out float cr, out float cg, out float cb);
                                R0 += cr * Wt[q]; G0 += cg * Wt[q]; B0 += cb * Wt[q];
                            }
                        }
                        float rv = rel[p], lum = (.3f * R0 + .59f * G0 + .11f * B0) / Mathf.Max(fw, .001f) / 235f;
                        float rl2 = rv <= 1 ? 1 + Relief * (rv - 1) : 1 + Relief * (rv - 1) * 1.6f * Mathf.Max(0, 1 - lum);
                        R0 = r * (1 - fw) + R0 * rl2; G0 = g * (1 - fw) + G0 * rl2; B0 = b * (1 - fw) + B0 * rl2;   // empty cells keep the blank frame
                        r += (R0 - r) * k; g += (G0 - g) * k; b += (B0 - b) * k;
                    }
                    outPx[p] = new Color32((byte)Mathf.Clamp(r, 0, 255), (byte)Mathf.Clamp(g, 0, 255), (byte)Mathf.Clamp(b, 0, 255), K.a);
                }
            if (data.style == "crystal") LegendaryLight(assign);
            // write back bottom-up
            var flip = new Color32[w * h];
            for (int y = 0; y < h; y++) Array.Copy(outPx, y * w, flip, (h - 1 - y) * w, w);
            output.SetPixels32(flip); output.Apply(false);
        }

        // Touching legendary cells on the blade form one group; each group gets one light at its middle (bloom, streaks, rays, hot core).
        void LegendaryLight(GemItem[] assign)
        {
            RegionData B = null; foreach (var r in data.regions) if (r.k == "blade") B = r; if (B == null) return;
            int cols = B.cols, rows = B.rows; float bw = B.x1 - B.x0, bh = B.y1 - B.y0;
            bool isL(int j) => assign[B.baseIndex + j] != null && assign[B.baseIndex + j].tier == 3;
            var seen = new HashSet<int>();
            for (int j = 0; j < cols * rows; j++)
            {
                if (seen.Contains(j) || !isL(j)) continue;
                var st = new Stack<int>(); var G = new List<int>(); st.Push(j); seen.Add(j);
                while (st.Count > 0)
                {
                    int q = st.Pop(); G.Add(q); int c = q % cols, r = q / cols;
                    foreach (var d in new[] { (1, 0), (-1, 0), (0, 1), (0, -1) })
                    { int c2 = c + d.Item1, r2 = r + d.Item2, kk = r2 * cols + c2; if (c2 >= 0 && c2 < cols && r2 >= 0 && r2 < rows && !seen.Contains(kk) && isL(kk)) { seen.Add(kk); st.Push(kk); } }
                }
                float sx = 0, sy = 0; var cs = new HashSet<int>();
                foreach (var q in G) { sx += q % cols + .5f; sy += q / cols + .5f; cs.Add(q % cols); }
                float cx = B.x0 + (cs.Count > 1 ? .5f : sx / G.Count / cols) * bw, cy = B.y0 + sy / G.Count / rows * bh, s = bw * (.42f + .07f * Mathf.Min(G.Count, 8));
                DrawLight(cx, cy, s);
            }
        }

        struct Blob { public float sx, sy, r, rot; public Vector2[] stops; }
        void DrawLight(float cx, float cy, float s)
        {
            var blobs = new List<Blob>
            {
                new Blob{ sx=1,   sy=1.25f, r=s*1.5f, stops=new[]{ new Vector2(0,.55f), new Vector2(.35f,.22f), new Vector2(1,0) } },
                new Blob{ sx=.10f,sy=3.4f,  r=s*.9f,  stops=new[]{ new Vector2(0,.95f), new Vector2(.5f,.35f),  new Vector2(1,0) } },
                new Blob{ sx=2.2f,sy=.09f,  r=s*.55f, stops=new[]{ new Vector2(0,.95f), new Vector2(.5f,.3f),   new Vector2(1,0) } },
            };
            foreach (var an in new[] { .6f, -.6f, 2.54f, -2.54f }) blobs.Add(new Blob { sx = 1.5f, sy = .05f, r = s * .5f, rot = an, stops = new[] { new Vector2(0, .7f), new Vector2(1, 0) } });
            blobs.Add(new Blob { sx = 1, sy = 1, r = s * .42f, stops = new[] { new Vector2(0, 1), new Vector2(.45f, .85f), new Vector2(1, 0) } });
            int R = Mathf.CeilToInt(s * 3.2f), x0 = Mathf.Max(0, (int)(cx - R)), x1 = Mathf.Min(w - 1, (int)(cx + R)), y0 = Mathf.Max(0, (int)(cy - R)), y1 = Mathf.Min(h - 1, (int)(cy + R));
            for (int y = y0; y <= y1; y++)
                for (int x = x0; x <= x1; x++)
                {
                    int p = y * w + x; var o = outPx[p]; if (o.a == 0) continue;   // only on the sword (canvas 'source-atop')
                    float r = o.r, g = o.g, b = o.b, dx = x - cx, dy = y - cy;
                    foreach (var bl in blobs)
                    {
                        float co = Mathf.Cos(-bl.rot), si = Mathf.Sin(-bl.rot), u = (dx * co - dy * si) / bl.sx, v = (dx * si + dy * co) / bl.sy;
                        float t = Mathf.Sqrt(u * u + v * v) / bl.r; if (t >= 1) continue;
                        float al = 0; for (int i = 0; i < bl.stops.Length - 1; i++) if (t <= bl.stops[i + 1].x) { var A = bl.stops[i]; var Bs = bl.stops[i + 1]; al = Mathf.Lerp(A.y, Bs.y, (t - A.x) / (Bs.x - A.x)); break; }
                        r += (255 - r) * al; g += (255 - g) * al; b += (255 - b) * al;
                    }
                    outPx[p] = new Color32((byte)r, (byte)g, (byte)b, o.a);
                }
        }
    }
}
