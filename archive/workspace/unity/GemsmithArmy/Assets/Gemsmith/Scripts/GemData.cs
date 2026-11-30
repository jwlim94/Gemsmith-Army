using UnityEngine;

namespace Gemsmith
{
    // One kind of gem. Same numbers as the forge mock-up in the SOT (chapter 4).
    public class GemDef
    {
        public string id;        // file name prefix, e.g. "ruby" -> Resources/Gemsmith/Gems/ruby_0..3
        public string name;      // shown to the player
        public Color32 col;      // average colour, used for flashes
        public string stat;
        public float[] values;   // stat per tier: common, rare, epic, legendary
        public string unit;
        public string prefix;
        // Recolour of the shared ruby textures: hue (degrees), saturation scale, brightness scale, gamma. null = ruby as drawn
        public bool recolour;
        public float h, s, v, g;

        public string Format(float x)
        {
            string num = (Mathf.Round(x * 10f) / 10f).ToString();
            bool plus = unit != "%" && x % 1f == 0f;
            return (prefix ?? "") + (plus ? "+" : "") + num + unit;
        }
    }

    public static class Gems
    {
        public static readonly string[] TierNames = { "일반", "희귀", "영웅", "전설" };
        public static readonly int[] TierPoints = { 10, 16, 24, 36 };

        public static readonly GemDef[] All =
        {
            new GemDef{ id="ruby",      name="루비",       col=new Color32(226,50,74,255),  stat="위력",       values=new[]{5f,8,12,18},     unit="" },
            new GemDef{ id="topaz",     name="토파즈",     col=new Color32(255,218,48,255), stat="공격속도",   values=new[]{4f,6,9,14},      unit="%", recolour=true, h=47,  s=.95f, v=1.12f, g=.72f },
            new GemDef{ id="amethyst",  name="자수정",     col=new Color32(162,92,224,255), stat="치명타 확률", values=new[]{3f,5,7,10},      unit="%", recolour=true, h=275, s=.85f, v=1f,    g=.92f },
            new GemDef{ id="diamond",   name="다이아몬드", col=new Color32(214,236,255,255),stat="관통",       values=new[]{4f,6,9,14},      unit="",  recolour=true, h=205, s=.16f, v=1.15f, g=.7f },
            new GemDef{ id="emerald",   name="에메랄드",   col=new Color32(44,190,112,255), stat="흡혈",       values=new[]{2f,3,5,7},       unit="%", recolour=true, h=146, s=.95f, v=1f,    g=.9f },
            new GemDef{ id="amber",     name="호박",       col=new Color32(240,116,32,255), stat="화상",       values=new[]{.5f,.8f,1.2f,1.6f}, unit="%", prefix="초당 ", recolour=true, h=24, s=1f, v=1.08f, g=.82f },
            new GemDef{ id="sapphire",  name="사파이어",   col=new Color32(54,114,236,255), stat="둔화",       values=new[]{8f,12,16,20},    unit="%", recolour=true, h=220, s=.95f, v=1f,    g=.92f },
            new GemDef{ id="turquoise", name="터키석",     col=new Color32(52,206,200,255), stat="기술 가속",  values=new[]{8f,12,18,26},    unit="",  recolour=true, h=176, s=.9f,  v=1.05f, g=.8f },
        };

        static readonly System.Collections.Generic.Dictionary<string, Sprite> icons = new System.Collections.Generic.Dictionary<string, Sprite>();

        public static Sprite Icon(GemDef gem, int tier)
        {
            string key = gem.id + "_" + tier;
            if (icons.TryGetValue(key, out var sp)) return sp;
            var tex = Resources.Load<Texture2D>("Gemsmith/Gems/" + key);
            if (tex == null) { Debug.LogError("Missing gem picture: Resources/Gemsmith/Gems/" + key); return null; }
            sp = Sprite.Create(tex, new Rect(0, 0, tex.width, tex.height), new Vector2(.5f, .5f), 100f);
            icons[key] = sp;
            return sp;
        }
    }

    // A gem sitting in a cell or in the bag
    public class GemItem
    {
        public GemDef gem;
        public int tier;
        public GemItem(GemDef g, int t) { gem = g; tier = t; }
    }
}
