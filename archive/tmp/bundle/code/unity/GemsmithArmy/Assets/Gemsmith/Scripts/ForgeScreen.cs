using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace Gemsmith
{
    // First Unity test: the forge screen with one sword (보병 검, 8 cells).
    // Put this on one empty GameObject and press Play. It builds the whole screen from code,
    // so there is nothing to drag around in the editor yet.
    //  - click a gem in the bag  -> it flies into the first empty cell
    //  - click a filled cell     -> the gem goes back to the bag
    //  - buttons: new bag, fill all legendary, clear
    public class ForgeScreen : MonoBehaviour
    {
        public string swordFolder = "Gemsmith/Swords/short";
        public int bagSize = 40;

        SwordArt art;
        GemItem[] assign;
        readonly List<GemItem> bag = new List<GemItem>();
        Font font;
        RectTransform root, swordBox, gridBox, bagBox;
        RawImage swordImg;
        Image flashImg;
        Text statsText, titleText, bannerText;
        readonly List<Button> cellButtons = new List<Button>();
        readonly List<Image> cellIcons = new List<Image>();
        AudioSource audioSrc;
        float shake;

        static readonly Color BG = new Color32(27, 16, 53, 255), PANEL = new Color32(44, 28, 84, 255), SLOT = new Color32(66, 46, 116, 255), INK = new Color32(27, 16, 53, 255);

        void Start()
        {
            font = Font.CreateDynamicFontFromOSFont(new[] { "Apple SD Gothic Neo", "Malgun Gothic", "Noto Sans CJK KR", "NanumGothic", "Arial" }, 32);
            if (Camera.main != null) { Camera.main.clearFlags = CameraClearFlags.SolidColor; Camera.main.backgroundColor = BG; }
            audioSrc = gameObject.AddComponent<AudioSource>();

            try { art = SwordArt.Load(swordFolder); }
            catch (System.Exception e) { Debug.LogError(e.Message); return; }
            assign = new GemItem[art.data.cells.Length];

            BuildUI();
            NewBag();
            Redraw(-1);
        }

        // ---------- UI built from code ----------
        void BuildUI()
        {
            if (FindFirstObjectByType<EventSystem>() == null)
            {
                var es = new GameObject("EventSystem", typeof(EventSystem));
#if ENABLE_INPUT_SYSTEM
                es.AddComponent<UnityEngine.InputSystem.UI.InputSystemUIInputModule>();
#else
                es.AddComponent<StandaloneInputModule>();
#endif
            }
            var cv = new GameObject("ForgeCanvas", typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
            cv.GetComponent<Canvas>().renderMode = RenderMode.ScreenSpaceOverlay;
            var sc = cv.GetComponent<CanvasScaler>(); sc.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize; sc.referenceResolution = new Vector2(1920, 1080); sc.matchWidthOrHeight = .5f;
            root = Box("Root", cv.transform, Vector2.zero, new Vector2(1920, 1080), Color.clear);

            titleText = Label("Title", root, new Vector2(0, 490), new Vector2(1200, 70), 46, TextAnchor.MiddleCenter);
            titleText.text = art.data.name + "  ·  " + art.data.tier + "  ·  " + art.data.cells.Length + "칸";

            // left: cell grid (same layout as the SOT forge)
            gridBox = Box("Grid", root, new Vector2(-620, 0), new Vector2(420, 820), PANEL);
            float s = Mathf.Min(100f, 700f / art.data.rows, 340f / art.data.cols);
            for (int i = 0; i < art.data.cells.Length; i++)
            {
                var c = art.data.cells[i];
                float x = (c.x + .5f - art.data.cols / 2f) * s, y = -(c.y + .5f - art.data.rows / 2f) * s;
                var slot = Box("Cell" + i, gridBox, new Vector2(x, y), new Vector2(s - 10, s - 10), SLOT);
                var icon = Box("Icon", slot, Vector2.zero, new Vector2(s - 16, s - 16), Color.white).GetComponent<Image>();
                icon.enabled = false; icon.preserveAspect = true;
                var btn = slot.gameObject.AddComponent<Button>(); int idx = i; btn.onClick.AddListener(() => Unplace(idx));
                cellButtons.Add(btn); cellIcons.Add(icon);
            }

            // middle: the sword
            swordBox = Box("SwordBox", root, new Vector2(-40, -10), new Vector2(600, 940), Color.clear);
            float k = 900f / art.h;
            var ring = new GameObject("Ring", typeof(RectTransform), typeof(RawImage)).GetComponent<RawImage>();
            ring.transform.SetParent(swordBox, false); ring.texture = art.ring; ring.raycastTarget = false;
            ring.rectTransform.sizeDelta = new Vector2(art.ring.width * k, art.ring.height * k);
            swordImg = new GameObject("Sword", typeof(RectTransform), typeof(RawImage)).GetComponent<RawImage>();
            swordImg.transform.SetParent(swordBox, false); swordImg.texture = art.output; swordImg.raycastTarget = false;
            swordImg.rectTransform.sizeDelta = new Vector2(art.w * k, art.h * k);

            // right: bag + stats + buttons
            bagBox = Box("Bag", root, new Vector2(600, 150), new Vector2(560, 560), PANEL);
            statsText = Label("Stats", root, new Vector2(600, -270), new Vector2(560, 260), 30, TextAnchor.UpperLeft);
            Btn("새 가방", new Vector2(420, -460), NewBag);
            Btn("전부 전설", new Vector2(600, -460), () => FillAll(3));
            Btn("비우기", new Vector2(780, -460), ClearAll);

            bannerText = Label("Banner", root, new Vector2(-40, 0), new Vector2(900, 160), 110, TextAnchor.MiddleCenter);
            bannerText.color = new Color32(255, 210, 63, 255); bannerText.gameObject.AddComponent<Outline>().effectColor = INK;
            bannerText.text = ""; bannerText.raycastTarget = false;

            flashImg = Box("Flash", root, Vector2.zero, new Vector2(1920, 1080), new Color(1, 1, 1, 0)).GetComponent<Image>();
            flashImg.raycastTarget = false;
        }

        RectTransform Box(string n, Transform parent, Vector2 pos, Vector2 size, Color col)
        {
            var go = new GameObject(n, typeof(RectTransform), typeof(Image));
            go.transform.SetParent(parent, false);
            var rt = (RectTransform)go.transform; rt.anchoredPosition = pos; rt.sizeDelta = size;
            var im = go.GetComponent<Image>(); im.color = col; im.raycastTarget = col.a > 0;
            return rt;
        }

        Text Label(string n, Transform parent, Vector2 pos, Vector2 size, int fs, TextAnchor al)
        {
            var go = new GameObject(n, typeof(RectTransform), typeof(Text));
            go.transform.SetParent(parent, false);
            var rt = (RectTransform)go.transform; rt.anchoredPosition = pos; rt.sizeDelta = size;
            var t = go.GetComponent<Text>(); t.font = font; t.fontSize = fs; t.alignment = al; t.color = Color.white; t.raycastTarget = false;
            return t;
        }

        void Btn(string label, Vector2 pos, UnityEngine.Events.UnityAction act)
        {
            var b = Box("Btn_" + label, root, pos, new Vector2(160, 64), new Color32(255, 77, 141, 255));
            b.gameObject.AddComponent<Button>().onClick.AddListener(act);
            var t = Label("T", b, Vector2.zero, new Vector2(160, 64), 28, TextAnchor.MiddleCenter); t.text = label;
        }

        // ---------- bag ----------
        void NewBag()
        {
            ClearAll(); bag.Clear();
            int[] weight = { 46, 32, 16, 6 };   // tier odds, same as the mock-up
            for (int i = 0; i < bagSize; i++)
            {
                float r = Random.value * 100; int t = 0; for (int q = 0; q < 4; q++) { if (r < weight[q]) { t = q; break; } r -= weight[q]; }
                bag.Add(new GemItem(Gems.All[Random.Range(0, Gems.All.Length)], t));
            }
            RenderBag();
        }

        void RenderBag()
        {
            foreach (Transform c in bagBox) Destroy(c.gameObject);
            const int perRow = 8; float s = 66;
            for (int i = 0; i < bag.Count; i++)
            {
                int cx = i % perRow, cy = i / perRow;
                var slot = Box("Slot" + i, bagBox, new Vector2((cx - (perRow - 1) / 2f) * s, 230 - cy * s), new Vector2(s - 6, s - 6), SLOT);
                var it = bag[i]; if (it == null) continue;
                var icon = Box("Gem", slot, Vector2.zero, new Vector2(s - 8, s - 8), Color.white).GetComponent<Image>();
                icon.sprite = Gems.Icon(it.gem, it.tier); icon.preserveAspect = true; icon.raycastTarget = false;
                int idx = i; slot.gameObject.AddComponent<Button>().onClick.AddListener(() => PlaceFromBag(idx));
            }
        }

        // ---------- placing ----------
        void PlaceFromBag(int k)
        {
            var it = bag[k]; if (it == null) return;
            int cell = System.Array.FindIndex(assign, a => a == null); if (cell < 0) return;
            bag[k] = null; assign[cell] = it;
            RenderBag(); Redraw(cell);
        }

        void Unplace(int i)
        {
            var it = assign[i]; if (it == null) return;
            assign[i] = null; int k = bag.IndexOf(null); if (k < 0) bag.Add(it); else bag[k] = it;
            RenderBag(); Redraw(-1); Tone(330, .12f, .15f, 200);
        }

        void FillAll(int tier)
        {
            for (int i = 0; i < assign.Length; i++) assign[i] = new GemItem(Gems.All[Random.Range(0, Gems.All.Length)], tier);
            Redraw(-2);
        }

        void ClearAll()
        {
            if (assign == null) return;
            for (int i = 0; i < assign.Length; i++) if (assign[i] != null) { int k = bag.IndexOf(null); if (k < 0) bag.Add(assign[i]); else bag[k] = assign[i]; assign[i] = null; }
            if (bagBox != null) RenderBag();
            Redraw(-1);
        }

        // changed >= 0: one gem went in (pop that cell). -2: everything changed at once
        void Redraw(int changed)
        {
            var t0 = Time.realtimeSinceStartup;
            art.Render(assign);
            if (changed == -1) Debug.Log($"Sword drawn in {(Time.realtimeSinceStartup - t0) * 1000:0} ms");

            for (int i = 0; i < assign.Length && i < cellIcons.Count; i++)
            {
                var a = assign[i]; cellIcons[i].enabled = a != null;
                if (a != null) cellIcons[i].sprite = Gems.Icon(a.gem, a.tier);
            }
            UpdateStats();
            bool full = System.Array.TrueForAll(assign, a => a != null);
            bannerText.text = "";

            if (changed >= 0)
            {
                var a = assign[changed];
                StartCoroutine(Pop(cellIcons[changed].rectTransform, 1.6f));
                StartCoroutine(Pop(swordImg.rectTransform, 1.04f + .02f * a.tier));
                shake = 6 + 5 * a.tier;
                Flash(a.gem.col, .10f + .08f * a.tier);
                Tone(520 * Mathf.Pow(1.26f, a.tier), .18f + .05f * a.tier, .25f, 900 + 300 * a.tier);   // higher and longer for better gems
                if (a.tier == 3) Tone(1560, .35f, .12f, 2400, .06f);
            }
            if (full && changed != -1)
            {
                bannerText.text = "완성!";
                StartCoroutine(Pop(bannerText.rectTransform, 1.5f));
                shake = 22; Flash(Color.white, .5f);
                Tone(523, .5f, .22f, 0); Tone(659, .5f, .2f, 0, .08f); Tone(784, .7f, .2f, 0, .16f); Tone(1046, .9f, .18f, 0, .24f);
            }
        }

        void UpdateStats()
        {
            var sum = new float[Gems.All.Length]; int pts = 0;
            foreach (var a in assign) if (a != null) { sum[System.Array.IndexOf(Gems.All, a.gem)] += a.gem.values[a.tier]; pts += Gems.TierPoints[a.tier]; }
            var sb = new System.Text.StringBuilder();
            sb.Append("세공 점수  ").Append(pts).Append('\n');
            for (int i = 0; i < Gems.All.Length; i++) if (sum[i] > 0) sb.Append(Gems.All[i].stat).Append("  ").Append(Gems.All[i].Format(sum[i])).Append("   ");
            statsText.text = sb.ToString();
        }

        // ---------- feel: pop, shake, flash, sound ----------
        IEnumerator Pop(RectTransform rt, float peak)
        {
            float d = .22f;
            for (float t = 0; t < d; t += Time.deltaTime)
            {
                float u = t / d, k = 1 + (peak - 1) * Mathf.Sin(u * Mathf.PI) * (1 - u * .4f);
                rt.localScale = Vector3.one * k; yield return null;
            }
            rt.localScale = Vector3.one;
        }

        void Flash(Color c, float a) { c.a = a; flashImg.color = c; }

        void Update()
        {
            if (flashImg != null && flashImg.color.a > 0) { var c = flashImg.color; c.a = Mathf.Max(0, c.a - Time.deltaTime * 2.5f); flashImg.color = c; }
            if (swordBox != null)
            {
                shake = Mathf.Max(0, shake - Time.deltaTime * 60);
                swordBox.anchoredPosition = new Vector2(-40, -10) + Random.insideUnitCircle * shake;
            }
        }

        // A little synth so the test needs no sound files: a sine 'ding' sliding to `slide` Hz, plus a click of noise
        void Tone(float f, float dur, float vol, float slide, float delay = 0)
        {
            int rate = AudioSettings.outputSampleRate, n = Mathf.CeilToInt(rate * dur);
            var clip = AudioClip.Create("tone", n, 1, rate, false); var d = new float[n];
            float ph = 0;
            for (int i = 0; i < n; i++)
            {
                float u = (float)i / n, fr = slide > 0 ? Mathf.Lerp(f, slide, u * u) : f;
                ph += 2 * Mathf.PI * fr / rate;
                float env = Mathf.Min(1, i / (rate * .006f)) * Mathf.Pow(1 - u, 3);
                d[i] = (Mathf.Sin(ph) * .8f + Mathf.Sin(ph * 2.01f) * .2f) * env * vol;
                if (i < rate * .012f) d[i] += (Random.value * 2 - 1) * vol * .6f * (1 - i / (rate * .012f));
            }
            clip.SetData(d, 0);
            if (delay <= 0) audioSrc.PlayOneShot(clip); else StartCoroutine(Later(delay, () => audioSrc.PlayOneShot(clip)));
        }

        IEnumerator Later(float t, System.Action a) { yield return new WaitForSeconds(t); a(); }
    }
}
