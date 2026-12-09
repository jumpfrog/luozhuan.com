"""Editorial content and structured data for luozhuan.com.

Only pages with enough source-backed material are published in this build.
The wider atlas is represented as a transparent research register rather than
as empty doorway pages.
"""

from __future__ import annotations

from typing import Any


SITE = {
    "name": "Luozhuan",
    "name_cn": "摞砖",
    "domain": "luozhuan.com",
    "tagline": "An atlas of China's living crafts",
    "description": (
        "Field-led English guides to Chinese ethnic crafts: the techniques, "
        "materials, motifs, places and people that keep them alive."
    ),
    "email": "hello@luozhuan.com",
    "launch_date": "2026-12-08",
    "editorial_desk": "Luozhuan Research Desk",
    "nav": [
        {"label": "Crafts", "url": "/crafts/"},
        {"label": "Ethnic groups", "url": "/ethnic-groups/"},
        {"label": "Places", "url": "/regions/"},
        {"label": "Objects", "url": "/objects/"},
        {"label": "Guides", "url": "/guides/"},
    ],
}


IMAGES: dict[str, dict[str, str]] = {
    "miao-red-dragon": {
        "alt": (
            "Bright red Miao embroidered textile showing a rider on a pink "
            "dragon, birds, bats and flowers in blue, green, pink and white."
        ),
        "caption": (
            "“Festival” (庆节), a Miao embroidery panel from Xijiang, "
            "Qiandongnan, Guizhou."
        ),
        "credit": (
            "Plate from Luo Xingmei, “A Study of the Art of Miao Embroidery "
            "Patterns in Xijiang Town, Southeast Guizhou” (2012)."
        ),
        "source": "luo2012",
    },
    "miao-family-panel": {
        "alt": (
            "Black cloth embroidered with a dense mirrored grid of stylised "
            "ancestor figures, butterflies and small animals in pink, blue, "
            "green and orange."
        ),
        "caption": (
            "A “family portrait” (全家福) composition: repeated human figures "
            "and butterfly forms are built into a tightly mirrored field."
        ),
        "credit": (
            "Plate from Luo Xingmei, “A Study of the Art of Miao Embroidery "
            "Patterns in Xijiang Town, Southeast Guizhou” (2012)."
        ),
        "source": "luo2012",
    },
    "miao-flower-panel": {
        "alt": (
            "Close view of a dark embroidered panel with a central floral "
            "medallion in pink, red, blue and gold, surrounded by curling "
            "floral borders."
        ),
        "caption": (
            "Floral medallion on dark ground. The plate isolates one recurring "
            "unit of the Xijiang pattern vocabulary."
        ),
        "credit": (
            "Plate from Luo Xingmei, “A Study of the Art of Miao Embroidery "
            "Patterns in Xijiang Town, Southeast Guizhou” (2012)."
        ),
        "source": "luo2012",
    },
    "huian-green-vest": {
        "alt": (
            "Front of a short green Hui'an woman's vest, with pale embroidered "
            "appliqué edging and a narrow front opening."
        ),
        "caption": (
            "Hui'an woman's waistcoat, Fujian. The garment is deliberately "
            "short; the decorative work is concentrated at its edges."
        ),
        "credit": (
            "Plate from Zhang Yunfan, “Research on Embroidery Patterns of "
            "Fujian Hui'an Women's Wear” (2019)."
        ),
        "source": "zhang2019",
    },
    "huian-green-vest-back": {
        "alt": (
            "Back view of a short green Hui'an woman's vest with embroidered "
            "white and pink edge trim."
        ),
        "caption": "Back view of the same Hui'an waistcoat.",
        "credit": (
            "Plate from Zhang Yunfan, “Research on Embroidery Patterns of "
            "Fujian Hui'an Women's Wear” (2019)."
        ),
        "source": "zhang2019",
    },
    "huian-textile-stack": {
        "alt": (
            "Stack of narrow, richly embroidered Hui'an garment borders, with "
            "geometric, floral and figurative motifs."
        ),
        "caption": (
            "A stack of embroidered bands. Hui'an decorative work often runs "
            "as a narrow border rather than an all-over field."
        ),
        "credit": (
            "Plate from Zhang Yunfan, “Research on Embroidery Patterns of "
            "Fujian Hui'an Women's Wear” (2019)."
        ),
        "source": "zhang2019",
    },
    "huian-pale-set": {
        "alt": (
            "Two pale pink and blue embroidered butterfly-and-flower patches, "
            "shown side by side."
        ),
        "caption": (
            "Two appliqué-and-stitch patches in pale silk.  Butterfly and "
            "flower forms recur in Hui'an women's dress."
        ),
        "credit": (
            "Plate from Zhang Yunfan, “Research on Embroidery Patterns of "
            "Fujian Hui'an Women's Wear” (2019)."
        ),
        "source": "zhang2019",
    },
    "chaozhou-gold-dragon": {
        "alt": (
            "Close view of a golden raised-embroidery dragon on black cloth, "
            "with tightly couched metallic thread and layered relief."
        ),
        "caption": (
            "Raised goldwork dragon. Pad the shape first, then couch metallic "
            "thread over it; the result reads as relief rather than surface."
        ),
        "credit": (
            "Plate from Shi Xiaofeng, “Research on the Artistic Style of "
            "Chaozhou Embroidery Patterns” (2017)."
        ),
        "source": "shi2017",
    },
    "chaozhou-gold-phoenix": {
        "alt": (
            "Golden Chaozhou embroidered phoenix on pale blue cloth, with the "
            "thread built up in dense parallel rows."
        ),
        "caption": (
            "Couched gold phoenix. The metallic thread follows the drawing, "
            "while a finer silk thread holds it in place."
        ),
        "credit": (
            "Plate from Shi Xiaofeng, “Research on the Artistic Style of "
            "Chaozhou Embroidery Patterns” (2017)."
        ),
        "source": "shi2017",
    },
    "chaozhou-red-figures": {
        "alt": (
            "Red-ground Chaozhou embroidery with two lively human figures in "
            "blue, cream and gold, surrounded by stylised clouds."
        ),
        "caption": (
            "Figure scene on red ground. Narrative subjects sit easily beside "
            "the better-known dragon and phoenix repertoire."
        ),
        "credit": (
            "Plate from Shi Xiaofeng, “Research on the Artistic Style of "
            "Chaozhou Embroidery Patterns” (2017)."
        ),
        "source": "shi2017",
    },
    "chaozhou-red-disc": {
        "alt": (
            "Oval bustard-shaped Chaozhou embroidery panel in warm ochre and "
            "red, depicting small figures and birds."
        ),
        "caption": (
            "Small oval panel with figures and birds. The border treatment is "
            "as considered as the central scene."
        ),
        "credit": (
            "Plate from Shi Xiaofeng, “Research on the Artistic Style of "
            "Chaozhou Embroidery Patterns” (2017)."
        ),
        "source": "shi2017",
    },
    "chaozhou-festival-apron": {
        "alt": (
            "Long red and gold Chaozhou festival textile with layered figures, "
            "floral scrolls and dense metallic borders."
        ),
        "caption": (
            "A ceremonial textile in red and gold. Chaozhou work was made for "
            "temples, processions, operatic costume and family ceremonial use."
        ),
        "credit": (
            "Plate from Shi Xiaofeng, “Research on the Artistic Style of "
            "Chaozhou Embroidery Patterns” (2017)."
        ),
        "source": "shi2017",
    },
    "qiang-dark-floral": {
        "alt": (
            "Dark Qiang embroidered panel with rows of small geometric motifs "
            "above a dense field of pink and red floral rosettes."
        ),
        "caption": (
            "Qiang embroidered panel, Sichuan. Geometric banding and flower "
            "rosettes share one surface without one cancelling the other."
        ),
        "credit": (
            "Plate from Zhang Qiao, “A Comparative Study of Ma Liu and Qiang "
            "Embroidery Patterns” (2018)."
        ),
        "source": "zhangqiao2018",
    },
    "xiangxi-collar": {
        "alt": (
            "Embroidered collar or band from western Hunan with large purple "
            "and pink blossoms, green leaves and a bright geometric edge."
        ),
        "caption": (
            "Floral band from a western Hunan Miao garment. The edge is not a "
            "neutral finish; it is a second composition."
        ),
        "credit": (
            "Plate from Zhou Jinjuan's study of Miao dress embroidery in "
            "western Hunan."
        ),
        "source": "zhou2016",
    },
    "xiangxi-dragon-detail": {
        "alt": (
            "Close view of a red embroidered mask-like dragon face with blue "
            "and green accents, surrounded by scrolling forms."
        ),
        "caption": (
            "Dragon detail in saturated red, blue and green. The face is built "
            "from overlapping embroidered planes."
        ),
        "credit": (
            "Plate from Zhou Jinjuan's study of Miao dress embroidery in "
            "western Hunan."
        ),
        "source": "zhou2016",
    },
    "xiangxi-flower-band": {
        "alt": "Narrow black band with vivid pink, red and blue embroidered flowers.",
        "caption": (
            "Flower band. A single visual rhythm survives at the scale of a "
            "cuff, hem or collar."
        ),
        "credit": (
            "Plate from Zhou Jinjuan's study of Miao dress embroidery in "
            "western Hunan."
        ),
        "source": "zhou2016",
    },
    "bai-blue-peonies": {
        "alt": (
            "Two large pink and red peonies embroidered in satin stitch on "
            "bright blue satin, with green leaves and white clouds."
        ),
        "caption": (
            "Peonies and clouds on blue satin, Heqing, Yunnan. The petals are "
            "shaded from deep red through pink to white."
        ),
        "credit": (
            "Plate from Su Hongyan, “Research on Activating Design of "
            "Embroidery Patterns for the Bai Ethnic Group in Heqing” (2024)."
        ),
        "source": "su2024",
    },
    "bai-butterfly-spray": {
        "alt": (
            "Vertical black cloth panel with two pink peonies, green leaves "
            "and a purple and yellow butterfly at the base."
        ),
        "caption": (
            "Peony-and-butterfly spray. The motif is arranged as a vertical "
            "garden rather than a single isolated symbol."
        ),
        "credit": (
            "Plate from Su Hongyan, “Research on Activating Design of "
            "Embroidery Patterns for the Bai Ethnic Group in Heqing” (2024)."
        ),
        "source": "su2024",
    },
    "bai-peony-spray": {
        "alt": (
            "Narrow black textile panel with a vertical flowering branch and "
            "a butterfly below, embroidered in gold, green and pink."
        ),
        "caption": (
            "A second peony spray, photographed in the field. Small changes "
            "of scale and spacing produce a very different rhythm."
        ),
        "credit": (
            "Plate from Su Hongyan, “Research on Activating Design of "
            "Embroidery Patterns for the Bai Ethnic Group in Heqing” (2024)."
        ),
        "source": "su2024",
    },
}


SOURCES: dict[str, dict[str, str]] = {
    "luo2012": {
        "author": "Luo Xingmei",
        "author_cn": "骆醒妹",
        "title": (
            "A Study of the Art of Miao Embroidery Patterns in Xijiang Town, "
            "Southeast Guizhou"
        ),
        "title_cn": "黔东南西江镇苗族刺绣图案的艺术研究",
        "type": "Master's thesis",
        "institution": "Minzu University of China",
        "year": "2012",
        "language": "Chinese",
        "note": (
            "Field study of pattern types, embroidery methods and ceremonial "
            "dress in Xijiang."
        ),
    },
    "zhang2019": {
        "author": "Zhang Yunfan",
        "author_cn": "张云帆",
        "title": (
            "Research on Embroidery Patterns of Fujian Hui'an Women's Wear"
        ),
        "title_cn": "福建惠安女服饰刺绣纹样研究",
        "type": "Master's thesis",
        "institution": "Beijing Institute of Fashion Technology",
        "year": "2019",
        "language": "Chinese",
        "note": (
            "Documentation of Hui'an garment forms, stitch vocabulary, colour "
            "and pattern composition."
        ),
    },
    "shi2017": {
        "author": "Shi Xiaofeng",
        "author_cn": "施晓凤",
        "title": "Research on the Artistic Style of Chaozhou Embroidery Patterns",
        "title_cn": "潮绣图案艺术风格研究",
        "type": "Master's thesis",
        "institution": "Guangdong University of Technology",
        "year": "2017",
        "language": "Chinese",
        "note": (
            "Study of Chaozhou pattern subjects, padded goldwork and ceremonial "
            "use contexts."
        ),
    },
    "zhangqiao2018": {
        "author": "Zhang Qiao",
        "author_cn": "张乔",
        "title": "A Comparative Study of Ma Liu and Qiang Embroidery Patterns",
        "title_cn": "麻柳刺绣与羌族刺绣图案的比较研究",
        "type": "Master's thesis",
        "institution": "Chongqing Normal University",
        "year": "2018",
        "language": "Chinese",
        "note": (
            "Side-by-side analysis of Qiang and Ma Liu motif, colour and stitch "
            "preferences."
        ),
    },
    "su2024": {
        "author": "Su Hongyan",
        "author_cn": "苏鸿燕",
        "title": (
            "Research on Activating Design of Embroidery Patterns for the Bai "
            "Ethnic Group in Heqing"
        ),
        "title_cn": "鹤庆白族刺绣图案活化设计研究",
        "type": "Master's thesis",
        "institution": "Yunnan Arts University",
        "year": "2024",
        "language": "Chinese",
        "note": (
            "Field-based account of Heqing Bai motif categories, colour "
            "gradation and present-day design practice."
        ),
    },
    "zhou2016": {
        "author": "Zhou Jinjuan",
        "author_cn": "周金娟",
        "title": (
            "Research on the Formal Language of Miao Dress Embroidery Patterns "
            "in Western Hunan"
        ),
        "title_cn": "湘西苗族服饰刺绣纹样形式语言研究",
        "type": "Master's thesis",
        "institution": "Jishou University",
        "year": "2016",
        "language": "Chinese",
        "note": (
            "Analysis of composition, motif and colour in western Hunan Miao "
            "dress. The published article by Zhou and Wu (2011) covers related "
            "material."
        ),
    },
    "li2023": {
        "author": "Li Shiqiang",
        "author_cn": "李诗强",
        "title": "Miao Embroidery Butterfly Pattern Cultural and Creative Product Design",
        "title_cn": "苗族刺绣蝴蝶图案文创产品设计",
        "type": "Master's thesis",
        "institution": "Shanghai University of Engineering Science",
        "year": "2023",
        "language": "Chinese",
        "note": (
            "Study of Miao butterfly motifs and their modern graphic "
            "translation."
        ),
    },
    "yang2008": {
        "author": "Yang Tao",
        "author_cn": "杨涛",
        "title": (
            "Research on Miao Embroidery Craft in Southeast Guizhou and Its "
            "Application"
        ),
        "title_cn": "黔东南苗族刺绣工艺研究及其运用",
        "type": "Master's thesis",
        "institution": "Southwest Jiaotong University",
        "year": "2008",
        "language": "Chinese",
        "note": (
            "Technical survey of embroidery families around Qiandongnan, "
            "including stitch structure and material use."
        ),
    },
    "xiao2026": {
        "author": "Xiao Qingrui",
        "author_cn": "肖清芮",
        "title": (
            "A Comparative Study of Tibetan and Qiang Embroidery Art in Sichuan "
            "Region"
        ),
        "title_cn": "四川地区藏羌刺绣艺术比较研究",
        "type": "Master's thesis",
        "institution": "Sichuan Normal University",
        "year": "2026",
        "language": "Chinese",
        "note": (
            "Comparative study of Tibetan and Qiang embroidery placement, "
            "motif, colour, composition and stitch."
        ),
    },
    "ich": {
        "author": "UNESCO",
        "author_cn": "",
        "title": "Intangible Cultural Heritage and China's national inventory",
        "title_cn": "",
        "type": "Institutional reference",
        "institution": "UNESCO / China Intangible Cultural Heritage Network",
        "year": "n.d.",
        "language": "English / Chinese",
        "note": (
            "Used only as a starting point for status and terminology. Every "
            "specific claim is checked against the research listed above."
        ),
    },
}


FAMILIES: list[dict[str, Any]] = [
    {
        "name": "Textiles & dyeing",
        "name_cn": "纺织与印染",
        "url": "/crafts/textiles/",
        "description": "Cloth as a carrier of memory, rank and locality.",
        "crafts": "Embroidery · brocade · batik · tie-dye · blue calico · kesi",
        "mapped": 143,
        "status": "Open",
        "glyph": "thread",
        "colour": "indigo",
    },
    {
        "name": "Metalwork",
        "name_cn": "金属工艺",
        "url": "",
        "description": "Silver, gold and copper worked by hammer, fire and wire.",
        "crafts": "Silverwork · cloisonné · filigree · repoussé · marbled copper",
        "mapped": 68,
        "status": "In research",
        "glyph": "ring",
        "colour": "gold",
    },
    {
        "name": "Woodwork & architecture",
        "name_cn": "木作与建筑装饰",
        "url": "",
        "description": "Structure and ornament in timber, brick and bracket.",
        "crafts": "Wood carving · brick carving · bracket sets · stilt houses",
        "mapped": 55,
        "status": "In research",
        "glyph": "bracket",
        "colour": "umber",
    },
    {
        "name": "Ceramics",
        "name_cn": "陶瓷",
        "url": "",
        "description": "The chemistry of clay, ash, glaze and fire.",
        "crafts": "Blue-and-white · celadon · Yixing · Jian ware · Dai pottery",
        "mapped": 55,
        "status": "In research",
        "glyph": "vessel",
        "colour": "jade",
    },
    {
        "name": "Paper & print",
        "name_cn": "纸与印刷",
        "url": "",
        "description": "Cutting, carving and transferring an image by hand.",
        "crafts": "Paper cutting · New Year prints · handmade paper",
        "mapped": 56,
        "status": "In research",
        "glyph": "cut",
        "colour": "madder",
    },
    {
        "name": "Painting",
        "name_cn": "绘画",
        "url": "",
        "description": "Pigment, ground and doctrine on the wall or scroll.",
        "crafts": "Thangka · murals · peasant painting · Dongba painting",
        "mapped": 50,
        "status": "In research",
        "glyph": "arch",
        "colour": "ochre",
    },
    {
        "name": "Performance objects",
        "name_cn": "表演道具",
        "url": "",
        "description": "Objects built to move, to be lit and to become a role.",
        "crafts": "Shadow puppets · Nuo masks · Tibetan opera masks",
        "mapped": 33,
        "status": "In research",
        "glyph": "mask",
        "colour": "saffron",
    },
    {
        "name": "Basketry",
        "name_cn": "竹藤草编",
        "url": "",
        "description": "Techniques that turn linear growth into volume.",
        "crafts": "Bamboo weaving · rattan · straw",
        "mapped": 32,
        "status": "In research",
        "glyph": "weave",
        "colour": "moss",
    },
    {
        "name": "Lacquer",
        "name_cn": "漆艺",
        "url": "",
        "description": "Layers of resin, colour and time.",
        "crafts": "Carved lacquer · mother-of-pearl inlay · raw lacquer",
        "mapped": 27,
        "status": "In research",
        "glyph": "drop",
        "colour": "lacquer",
    },
    {
        "name": "Instrument making",
        "name_cn": "乐器制作",
        "url": "",
        "description": "Resonance shaped from wood, skin, gourd and wire.",
        "crafts": "Guqin · pipa · lusheng · morin khuur · bronze drum",
        "mapped": 46,
        "status": "In research",
        "glyph": "string",
        "colour": "clay",
    },
]


ETHNIC_GROUPS = [
    "Achang", "Bai", "Blang", "Bouyei", "Dai", "Daur", "De'ang", "Dong",
    "Dongxiang", "Drung", "Ewenki", "Gelao", "Hani", "Han", "Hui", "Jing",
    "Jingpo", "Jino", "Kazakh", "Kyrgyz", "Lahu", "Lhoba", "Li", "Lisu",
    "Manchu", "Maonan", "Miao", "Monba", "Mongol", "Mulao", "Naxi", "Nu",
    "Oroqen", "Pumi", "Qiang", "Russian", "Salar", "She", "Shui", "Tajik",
    "Tatar", "Tibetan", "Tu", "Tujia", "Uyghur", "Uzbek", "Va", "Xibe",
    "Yao", "Yi", "Yugur", "Zhuang", "Hakka", "Tanka", "Hui'an",
]


STITCH_MARKS = {
    "split": {
        "label": "破线",
        "description": "A silk thread opened into finer filaments.",
        "svg": """
        <svg viewBox="0 0 320 220" role="img" aria-label="Diagram of one silk thread separating into fine filaments">
          <rect width="320" height="220" fill="#102c42"/>
          <path d="M44 72 C100 72 116 102 158 108 S236 70 278 74" fill="none" stroke="#e6a72e" stroke-width="9" stroke-linecap="round"/>
          <path d="M44 95 C101 95 124 113 162 120 S236 98 278 99" fill="none" stroke="#b6342a" stroke-width="2" stroke-dasharray="9 8"/>
          <path d="M44 116 C102 116 130 126 166 134 S236 124 278 124" fill="none" stroke="#f3ead8" stroke-width="2" stroke-dasharray="5 7"/>
          <path d="M44 137 C103 137 136 141 170 149 S236 145 278 145" fill="none" stroke="#7c9cb2" stroke-width="2" stroke-dasharray="4 8"/>
          <path d="M44 158 C104 158 142 158 174 164 S236 165 278 164" fill="none" stroke="#e6a72e" stroke-width="2" stroke-dasharray="3 7"/>
        </svg>
        """,
    },
    "satin": {
        "label": "平绣",
        "description": "Parallel stitches build a light-catching plane.",
        "svg": """
        <svg viewBox="0 0 320 220" role="img" aria-label="Diagram of parallel satin stitches">
          <rect width="320" height="220" fill="#b53329"/>
          <g stroke="#f4ead7" stroke-width="7" stroke-linecap="round">
            <path d="M74 48 L74 171"/><path d="M91 42 L91 169"/><path d="M108 40 L108 170"/>
            <path d="M125 41 L125 171"/><path d="M142 44 L142 172"/><path d="M159 47 L159 173"/>
            <path d="M176 47 L176 173"/><path d="M193 44 L193 171"/><path d="M210 41 L210 170"/>
            <path d="M227 40 L227 169"/><path d="M244 43 L244 169"/>
          </g>
          <path d="M58 37 Q160 20 262 38" fill="none" stroke="#e6a72e" stroke-width="3" stroke-dasharray="7 8"/>
          <path d="M58 183 Q160 200 262 182" fill="none" stroke="#e6a72e" stroke-width="3" stroke-dasharray="7 8"/>
        </svg>
        """,
    },
    "paper": {
        "label": "贴花",
        "description": "A paper or cloth shape is laid down, then stitched.",
        "svg": """
        <svg viewBox="0 0 320 220" role="img" aria-label="Diagram of layered appliqué shapes">
          <rect width="320" height="220" fill="#efe7d8"/>
          <path d="M74 56 L154 36 L239 79 L218 167 L127 184 L61 128 Z" fill="#123a5b" opacity=".18" stroke="#123a5b" stroke-width="2" stroke-dasharray="6 7"/>
          <path d="M89 70 L160 52 L225 88 L207 154 L132 168 L78 125 Z" fill="#b53329"/>
          <path d="M106 82 L162 69 L207 94 L194 143 L139 153 L96 123 Z" fill="#e6a72e"/>
          <path d="M121 94 L163 84 L190 101 L182 132 L146 138 L114 118 Z" fill="#f2eadb" stroke="#123a5b" stroke-width="2"/>
          <path d="M72 41 L249 185" stroke="#123a5b" stroke-width="2" stroke-dasharray="3 8" opacity=".35"/>
        </svg>
        """,
    },
    "shade": {
        "label": "晕色",
        "description": "A sequence of colours creates light without dyeing.",
        "svg": """
        <svg viewBox="0 0 320 220" role="img" aria-label="Diagram of graded embroidery colours">
          <rect width="320" height="220" fill="#0e273d"/>
          <defs>
            <linearGradient id="grad" x1="0" x2="1">
              <stop offset="0" stop-color="#f5e7d3"/>
              <stop offset=".35" stop-color="#ef9fae"/>
              <stop offset=".62" stop-color="#c83f3b"/>
              <stop offset="1" stop-color="#6e1425"/>
            </linearGradient>
          </defs>
          <path d="M54 113 C90 44 226 42 268 112 C226 177 90 180 54 113 Z" fill="none" stroke="url(#grad)" stroke-width="34"/>
          <path d="M54 113 C90 44 226 42 268 112 C226 177 90 180 54 113 Z" fill="none" stroke="#d7a13a" stroke-width="2" stroke-dasharray="4 8"/>
          <path d="M82 112 C111 75 209 74 239 111 C210 149 111 151 82 112 Z" fill="#102c42" stroke="#efe8d9" stroke-width="2"/>
          <circle cx="160" cy="111" r="14" fill="#e6a72e"/>
        </svg>
        """,
    },
}


TRADITIONS = [
    {
        "kicker": "Guizhou · Miao",
        "title": "A family portrait in thread",
        "description": (
            "At Xijiang, mirrored figures and butterfly forms turn a garment "
            "into a dense ancestral field. The pattern is built to be read "
            "across the body, not admired as a single motif."
        ),
        "url": "/ethnic-groups/miao/",
        "image": "miao-family-panel",
        "image_position": "50% 45%",
    },
    {
        "kicker": "Hunan · Miao",
        "title": "The border is the subject",
        "description": (
            "In western Hunan, floral sprays, paired birds and geometric "
            "edging compete for the same narrow field. The edge is where the "
            "garment becomes legible."
        ),
        "url": "/crafts/embroidery/regions/hunan/",
        "image": "xiangxi-collar",
        "image_position": "50% 50%",
    },
    {
        "kicker": "Fujian · Hui'an",
        "title": "A vest built for the tide",
        "description": (
            "Hui'an women's dress is often described through silhouette. Look "
            "closer: labour, climate and local fashion are written into the "
            "length of the top and the placement of its borders."
        ),
        "url": "/crafts/embroidery/regions/fujian/",
        "image": "huian-green-vest",
        "image_position": "50% 50%",
    },
    {
        "kicker": "Guangdong · Chaozhou",
        "title": "Gold raised like relief",
        "description": (
            "Chaozhou makers pad the motif before couching metallic thread "
            "over it. The embroidery casts shadow; a dragon becomes a low "
            "sculpture on cloth."
        ),
        "url": "/crafts/embroidery/regions/guangdong/",
        "image": "chaozhou-gold-dragon",
        "image_position": "50% 45%",
    },
    {
        "kicker": "Sichuan · Qiang",
        "title": "Geometry with a pulse",
        "description": (
            "Qiang embroidery often sets strict geometric banding beside "
            "generous floral rosettes. The tension between grid and growth is "
            "the point."
        ),
        "url": "/ethnic-groups/qiang/",
        "image": "qiang-dark-floral",
        "image_position": "50% 45%",
    },
    {
        "kicker": "Yunnan · Bai",
        "title": "Colour that fades into light",
        "description": (
            "Heqing Bai embroiderers grade petals from deep red to white. The "
            "shading is not a generic gradient: it is a controlled sequence of "
            "floss colours."
        ),
        "url": "/ethnic-groups/bai/",
        "image": "bai-blue-peonies",
        "image_position": "50% 50%",
    },
]


TECHNIQUE_CARDS = [
    {
        "title": "Split-thread work",
        "cn": "破线绣",
        "url": "/crafts/embroidery/techniques/split-thread/",
        "description": "Silk floss is opened into finer filaments for a surface that looks almost painted.",
        "mark": "split",
    },
    {
        "title": "Satin-stitch filling",
        "cn": "平绣",
        "url": "/crafts/embroidery/techniques/satin-stitch/",
        "description": "Parallel stitches build a plane; direction and tension decide how it catches light.",
        "mark": "satin",
    },
    {
        "title": "Paper-mould appliqué",
        "cn": "贴花",
        "url": "/crafts/embroidery/techniques/paper-mold/",
        "description": "A cut shape is laid on the ground and then held with stitch. Pattern and structure arrive together.",
        "mark": "paper",
    },
    {
        "title": "Gradient shading",
        "cn": "晕色",
        "url": "/crafts/embroidery/techniques/shading/",
        "description": "A staged run of floss colours turns a flat petal into a lit form.",
        "mark": "shade",
    },
]


REGION_DOSSiers = [
    {
        "kicker": "Guizhou",
        "title": "Xijiang and the Qiandongnan pattern field",
        "url": "/crafts/embroidery/regions/guizhou/",
        "image": "miao-red-dragon",
        "description": "Dense narrative panels, mirrored animal forms and a ceremonial dress language built from many stitches.",
    },
    {
        "kicker": "Hunan",
        "title": "Western Hunan’s edge-led compositions",
        "url": "/crafts/embroidery/regions/hunan/",
        "image": "xiangxi-flower-band",
        "description": "Floral figures and dragon faces arranged for collars, cuffs and hems, where the body dictates the frame.",
    },
    {
        "kicker": "Fujian",
        "title": "Hui'an dress and coastal workwear",
        "url": "/crafts/embroidery/regions/fujian/",
        "image": "huian-textile-stack",
        "description": "A short jacket, wide trousers and tightly designed borders shaped by climate, work and local fashion.",
    },
    {
        "kicker": "Guangdong",
        "title": "Chaozhou’s raised ceremonial gold",
        "url": "/crafts/embroidery/regions/guangdong/",
        "image": "chaozhou-gold-phoenix",
        "description": "Padded metallic embroidery for temples, processions, opera and wedding costume.",
    },
    {
        "kicker": "Sichuan",
        "title": "Qiang geometry and renewal",
        "url": "/crafts/embroidery/regions/sichuan/",
        "image": "qiang-dark-floral",
        "description": "Geometric structure, floral colour and a living craft economy reshaped after disaster.",
    },
    {
        "kicker": "Yunnan",
        "title": "Heqing Bai florals and shaded colour",
        "url": "/crafts/embroidery/regions/yunnan/",
        "image": "bai-butterfly-spray",
        "description": "Peonies, butterflies and graded silk colour worked into clothing and household pieces.",
    },
]


OBJECTS = [
    {
        "title": "Embroidered collar",
        "url": "/crafts/embroidery/objects/embroidered-collar/",
        "image": "xiangxi-collar",
        "kicker": "Garment edge",
        "description": "A frame for the face and a second composition in its own right.",
    },
    {
        "title": "Embroidered sleeve panel",
        "url": "/crafts/embroidery/objects/embroidered-sleeve-panel/",
        "image": "miao-flower-panel",
        "kicker": "Garment panel",
        "description": "A scale at which a maker can improvise, repeat and vary a motif.",
    },
]


MOTIFS = [
    {
        "title": "Butterfly Mother",
        "url": "/crafts/embroidery/motifs/butterfly-mother/",
        "image": "bai-butterfly-spray",
        "kicker": "Miao · origin story",
        "description": "A figure tied to Miao creation narratives, but never repeated in only one form.",
    },
    {
        "title": "Phoenix",
        "url": "/crafts/embroidery/motifs/phoenix/",
        "image": "chaozhou-gold-phoenix",
        "kicker": "Cross-regional · auspicious bird",
        "description": "A courtly symbol, a ritual presence and a shape that changes with local technique.",
    },
]


GUIDES = [
    {
        "title": "Hand or machine? Reading embroidery",
        "url": "/guides/authenticity/embroidery/",
        "kicker": "Authenticity guide",
        "description": "A visual checklist for tension, repeat, reverse and wear—without pretending to be a certificate.",
    },
    {
        "title": "Buying ethnic embroidery",
        "url": "/guides/buying/embroidery/",
        "kicker": "Buying guide",
        "description": "Questions to ask, what photographs cannot show, and why provenance matters more than “ethnic” styling.",
    },
]


COLLECTIONS = [
    {
        "title": "One Thread, Four Moves",
        "url": "/collections/four-embroidery-methods/",
        "image": "miao-flower-panel",
        "kicker": "Visual essay",
        "description": "Split, fill, layer, shade: four ways a needle changes cloth.",
    },
    {
        "title": "Butterfly Mother and the Miao Dragon",
        "url": "/collections/butterfly-and-dragon/",
        "image": "miao-red-dragon",
        "kicker": "Motif study",
        "description": "Two mythic figures, many regional forms—and a warning against a single dictionary of meaning.",
    },
]


def p(html: str) -> dict[str, str]:
    return {"type": "p", "html": html}


def h2(text: str) -> dict[str, str]:
    return {"type": "h2", "text": text}


def h3(text: str) -> dict[str, str]:
    return {"type": "h3", "text": text}


def lead(html: str) -> dict[str, str]:
    return {"type": "lead", "html": html}


def quote(html: str, cite: str = "") -> dict[str, str]:
    return {"type": "quote", "html": html, "cite": cite}


def figure(image: str, caption: str = "", credit: str = "") -> dict[str, str]:
    return {
        "type": "figure",
        "image": image,
        "caption": caption,
        "credit": credit,
    }


def callout(title: str, html: str, variant: str = "note") -> dict[str, str]:
    return {"type": "callout", "title": title, "html": html, "variant": variant}


def keypoints(title: str, items: list[str]) -> dict[str, Any]:
    return {"type": "keypoints", "title": title, "items": items}


def bullets(items: list[str]) -> dict[str, Any]:
    return {"type": "ul", "items": items}


def steps(items: list[dict[str, str]]) -> dict[str, Any]:
    return {"type": "steps", "items": items}


def table(
    headers: list[str], rows: list[list[str]], caption: str = ""
) -> dict[str, Any]:
    return {
        "type": "table",
        "headers": headers,
        "rows": rows,
        "caption": caption,
    }


def link_cards(items: list[dict[str, str]]) -> dict[str, Any]:
    return {"type": "link_cards", "items": items}


def feature(image: str, kicker: str, title: str, description: str, url: str) -> dict[str, str]:
    return {
        "type": "feature",
        "image": image,
        "kicker": kicker,
        "title": title,
        "description": description,
        "url": url,
    }


UPDATED = "8 December 2026"


def page(
    *,
    path: str,
    kind: str,
    eyebrow: str,
    title: str,
    seo_title: str,
    description: str,
    lede: str,
    image: str = "",
    image_caption: str = "",
    image_credit: str = "",
    image_position: str = "50% 50%",
    meta: list[tuple[str, str]] | None = None,
    rail: list[tuple[str, str]] | None = None,
    blocks: list[dict[str, Any]] | None = None,
    sources: list[str] | None = None,
    related: list[dict[str, str]] | None = None,
    faq: list[dict[str, str]] | None = None,
    schema_type: str = "Article",
    parent: dict[str, str] | None = None,
) -> dict[str, Any]:
    return {
        "path": path,
        "kind": kind,
        "eyebrow": eyebrow,
        "title": title,
        "seo_title": seo_title,
        "description": description,
        "lede": lede,
        "image": image,
        "image_caption": image_caption,
        "image_credit": image_credit,
        "image_position": image_position,
        "meta": meta or [("Updated", UPDATED)],
        "rail": rail or [],
        "blocks": blocks or [],
        "sources": sources or [],
        "related": related or [],
        "faq": faq or [],
        "schema_type": schema_type,
        "parent": parent,
        "updated": UPDATED,
    }


ARTICLES: list[dict[str, Any]] = []

ARTICLES.append(
    page(
        path="/crafts/textiles/",
        kind="Craft family",
        eyebrow="Craft family · 纺织与印染",
        title="Textiles and dyeing",
        seo_title="Textiles and Dyeing of Ethnic China: A Field Guide",
        description=(
            "A curated entry into Chinese ethnic textiles: embroidery, brocade, "
            "batik, tie-dye and the material choices behind them."
        ),
        lede=(
            "Cloth carries what a community chooses to keep close: an edge, a "
            "colour, a repeated figure, a way of repairing. This family gathers "
            "the techniques that turn fibre into a visual language."
        ),
        image="miao-family-panel",
        image_caption=(
            "A dense mirrored composition worked on dark cloth in Xijiang, "
            "Guizhou. Cloth does not simply receive a pattern; it organises one."
        ),
        image_position="50% 45%",
        meta=[
            ("Published", UPDATED),
            ("Published dossiers", "1 of 7"),
            ("Research routes", "5"),
        ],
        rail=[
            ("Primary craft", "Embroidery"),
            ("Next in research", "Brocade, batik, tie-dye, blue calico, kesi"),
            ("Core question", "How does a material choice become a local style?"),
        ],
        blocks=[
            lead(
                "The textile family is the first public chapter of the atlas. "
                "It begins with embroidery because the supplied research allows "
                "us to make specific, source-linked claims about stitch, colour "
                "and use—not because embroidery represents all Chinese textile "
                "practice."
            ),
            h2("Why cloth comes first"),
            p(
                "A textile is never just a surface. Its ground determines how a "
                "thread sits, how light behaves and how long the object can "
                "survive. A silk satin, a handspun cotton, a dark indigo cloth "
                "and a heavy wool all propose different kinds of drawing."
            ),
            p(
                "For communities in Guizhou, Hunan, Yunnan, Sichuan, Fujian and "
                "Guangdong, textile work also sits inside dress, ritual, "
                "household use and exchange. The same stitch can carry different "
                "meanings in different places. We therefore treat technique and "
                "context as one object of study."
            ),
            figure(
                "huian-textile-stack",
                (
                    "A stack of narrow embroidered borders from Hui'an, Fujian. "
                    "The unit of design is the band: it must work while wrapped, "
                    "folded and seen in motion."
                ),
            ),
            h2("The textile field"),
            p(
                "The long-term register covers seven textile crafts. Only the "
                "embroidery dossier is public at launch; the others remain in "
                "research until each has enough independent evidence to justify "
                "a page."
            ),
            link_cards(
                [
                    {
                        "kicker": "Published dossier",
                        "title": "Embroidery",
                        "description": (
                            "Stitch as surface, structure and social sign. Six "
                            "regional traditions, four technique dossiers and a "
                            "guide to reading the reverse."
                        ),
                        "url": "/crafts/embroidery/",
                        "image": "miao-red-dragon",
                    },
                    {
                        "kicker": "In research",
                        "title": "Brocade",
                        "description": (
                            "Pattern built on the loom rather than applied "
                            "afterwards. The research line begins with Yunjin, "
                            "Song, Shu and Zhuang weaving."
                        ),
                        "url": "",
                    },
                    {
                        "kicker": "In research",
                        "title": "Batik & tie-dye",
                        "description": (
                            "Resist methods in which the pattern is protected "
                            "from dye. The visual result depends as much on "
                            "wrinkling and binding as on the drawing."
                        ),
                        "url": "",
                    },
                    {
                        "kicker": "In research",
                        "title": "Blue calico & liangbu",
                        "description": (
                            "Two different relationships between indigo, cloth "
                            "and surface—one printed, one beaten to a sheen."
                        ),
                        "url": "",
                    },
                    {
                        "kicker": "In research",
                        "title": "Kesi",
                        "description": (
                            "A silk tapestry technique whose image is woven as "
                            "the cloth is built. Often mistaken for embroidery."
                        ),
                        "url": "",
                    },
                ]
            ),
            h2("Three ways to enter the family"),
            keypoints(
                "Choose a route, not a category",
                [
                    "<strong>By surface:</strong> begin with what the eye notices—shade, relief, pattern scale, the behaviour of an edge.",
                    "<strong>By structure:</strong> follow the thread path and the order of making. The reverse of an object often explains more than the front.",
                    "<strong>By place:</strong> compare what changes when the same motif is worked in a different climate, economy and dress system.",
                ],
            ),
            h2("What connects the techniques"),
            p(
                "Brocade, embroidery, batik and tie-dye are often displayed "
                "together as “textile arts,” but they operate at different "
                "moments. Weaving constructs the cloth; embroidery adds to it; "
                "resist dyeing changes it through protection and immersion. "
                "Keeping those operations distinct prevents the most common "
                "mistake in English-language craft writing: treating every "
                "patterned surface as decoration."
            ),
            p(
                "The public embroidery chapter makes that distinction concrete. "
                "It shows how one added thread can build a pictorial scene, "
                "strengthen a seam, stage a metallic relief or create a graded "
                "petal."
            ),
            callout(
                "A working principle",
                (
                    "A technique page should change the way you look at an "
                    "object. If the page could describe any craft after swapping "
                    "the nouns, it is not ready to publish."
                ),
                "principle",
            ),
            h2("Begin with embroidery"),
            p(
                "The embroidery dossier is designed as a small book: a general "
                "definition, six regional entries, four technique studies, two "
                "object readings and two motif essays. Each page links back to "
                "the material and forward to a related tradition."
            ),
            link_cards(
                [
                    {
                        "kicker": "Chapter",
                        "title": "The embroidery atlas",
                        "description": "Start with the main craft dossier.",
                        "url": "/crafts/embroidery/",
                        "image": "miao-red-dragon",
                    },
                    {
                        "kicker": "Visual essay",
                        "title": "One Thread, Four Moves",
                        "description": "A comparative study of split, fill, layer and shade.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                    {
                        "kicker": "Buyer's guide",
                        "title": "Buying ethnic embroidery",
                        "description": "Provenance, surface, repair and the limits of a photograph.",
                        "url": "/guides/buying/embroidery/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "zhang2019", "shi2017", "zhangqiao2018", "su2024"],
        related=[
            {
                "title": "Embroidery",
                "url": "/crafts/embroidery/",
                "kicker": "Craft dossier",
            },
            {
                "title": "Hand or machine?",
                "url": "/guides/authenticity/embroidery/",
                "kicker": "Guide",
            },
            {
                "title": "One Thread, Four Moves",
                "url": "/collections/four-embroidery-methods/",
                "kicker": "Collection",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/ethnic-groups/miao/",
        kind="Ethnic group",
        eyebrow="Ethnic group · 苗族",
        title="Miao art and craft",
        seo_title="Miao Art and Craft: Textiles, Silver and Motif Systems",
        description=(
            "An English introduction to Miao art and craft: embroidery, dress, "
            "silverwork, batik and regional variation, with a source-led focus "
            "on Guizhou and Hunan."
        ),
        lede=(
            "Miao artistic practice is often introduced through silver and "
            "festival dress. Those are real entry points, but the deeper system "
            "is textile: cloth, thread, pattern and the social occasions that "
            "make them visible."
        ),
        image="miao-red-dragon",
        image_caption=(
            "Miao embroidery panel from Xijiang, Qiandongnan. The figure of a "
            "rider on a dragon-like creature anchors a field of birds, bats and "
            "flowers."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Craft focus", "Textiles · silver"),
            ("Regions covered", "Guizhou · Hunan"),
            ("Evidence", "Luo 2012 · Zhou 2016 · Yang 2008"),
        ],
        rail=[
            ("Official English name", "Miao"),
            ("Chinese name", "苗族 (Miáozú)"),
            ("Major craft fields", "Embroidery · batik · brocade · silverwork · paper cutting"),
            ("Key point", "Regional and sub-group variation is substantial"),
        ],
        blocks=[
            lead(
                "“Miao” is an official ethnic-group category that contains "
                "substantial linguistic, regional and sartorial variation. "
                "English-language craft writing often ignores that variation, "
                "producing a generic “Miao style” assembled from unrelated "
                "objects. This page treats the category as a starting point, "
                "not a visual recipe."
            ),
            h2("A textile-led visual system"),
            p(
                "Luo Xingmei’s study of Xijiang records a dense pattern world: "
                "dragons, birds, fish, bronze drums, flowers, butterflies and "
                "human figures. Zhou Jinjuan’s work in western Hunan shows a "
                "different emphasis, with floral bands, dragons and geometric "
                "edges organised around collars, cuffs and hems. The contrast is "
                "instructive. Shared motifs do not produce identical garments."
            ),
            p(
                "Embroidery is also one part of a larger textile ecology. Batik, "
                "brocade, woven bands and appliqué can appear on the same "
                "garment, and silver jewellery adds another reflective layer. "
                "The whole ensemble is the visual system."
            ),
            h2("Craft fields"),
            table(
                ["Craft", "What to look for", "Where this atlas starts"],
                [
                    [
                        "Embroidery",
                        "Dense fills, mirrored composition, narrative and floral motifs",
                        "Xijiang (Guizhou), western Hunan",
                    ],
                    [
                        "Silverwork",
                        "Crowns, neck rings, breast ornaments, repoussé and filigree",
                        "Planned research dossier",
                    ],
                    [
                        "Batik",
                        "Wax-drawn resist patterns on indigo cloth",
                        "Planned research dossier",
                    ],
                    [
                        "Brocade",
                        "Pattern built on a loom, often geometric and banded",
                        "Planned research dossier",
                    ],
                ],
                "A first map, not a complete inventory.",
            ),
            h2("Embroidery as a field"),
            p(
                "The most useful way to look at Miao embroidery is to ask how "
                "the design behaves across a garment. A central panel, a sleeve "
                "band, a collar and a hem have different viewing distances and "
                "different wear. Makers adjust motif scale, border density and "
                "colour accordingly."
            ),
            p(
                "The “family portrait” pattern is a good example. It repeats "
                "human and butterfly forms across a near-square field. The "
                "composition is not a single story read left to right; it is a "
                "set of relations held in balance."
            ),
            figure(
                "miao-family-panel",
                (
                    "“Family portrait” pattern. Repetition and mirroring turn "
                    "individual figures into a social field."
                ),
            ),
            h2("Silver and textile together"),
            p(
                "Miao silverwork is often photographed in isolation, but it was "
                "worn with cloth. Neck rings, breast ornaments and headdresses "
                "create a high-contrast, reflective frame around the textile "
                "body. Any account that treats either one alone misses how the "
                "ensemble works."
            ),
            p(
                "The silver dossier will follow the same rule as this page: only "
                "publish when we can distinguish alloy questions, workshop "
                "practices and specific local forms. “Miao silver” is not a "
                "single material or guarantee of authenticity."
            ),
            h2("How to avoid a generic Miao aesthetic"),
            keypoints(
                "Three questions for design work",
                [
                    "<strong>Where exactly?</strong> Xijiang, western Hunan and other regions do not share one palette or garment shape.",
                    "<strong>Which technique?</strong> A silver ornament, a wax-resist cloth and an embroidered panel are different media with different logics.",
                    "<strong>Whose interpretation?</strong> If a motif’s meaning is assigned, say whether it comes from a source, a maker or your own reading.",
                ],
            ),
            callout(
                "Miao is not a pattern library",
                (
                    "Contemporary brands frequently collage dragon, butterfly, "
                    "silver and batik into a single “Miao” surface. That "
                    "collage may be visually effective, but it should not be "
                    "presented as ethnographic accuracy. Say what you have "
                    "combined and why."
                ),
                "caution",
            ),
            h2("Start here"),
            link_cards(
                [
                    {
                        "kicker": "Region",
                        "title": "Xijiang and Qiandongnan",
                        "description": "The pattern field in Guizhou.",
                        "url": "/crafts/embroidery/regions/guizhou/",
                    },
                    {
                        "kicker": "Region",
                        "title": "Western Hunan",
                        "description": "Edge-led composition in Miao dress.",
                        "url": "/crafts/embroidery/regions/hunan/",
                    },
                    {
                        "kicker": "Motif",
                        "title": "Butterfly Mother",
                        "description": "A mythic figure and its visual variants.",
                        "url": "/crafts/embroidery/motifs/butterfly-mother/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "zhou2016", "yang2008", "li2023"],
        related=[
            {
                "title": "Xijiang and Qiandongnan",
                "url": "/crafts/embroidery/regions/guizhou/",
                "kicker": "Region",
            },
            {
                "title": "Western Hunan",
                "url": "/crafts/embroidery/regions/hunan/",
                "kicker": "Region",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/ethnic-groups/qiang/",
        kind="Ethnic group",
        eyebrow="Ethnic group · 羌族",
        title="Qiang art and craft",
        seo_title="Qiang Art and Craft: Embroidery, Geometry and Place",
        description=(
            "An introduction to Qiang art and craft in Sichuan: geometric and "
            "floral embroidery, material culture and the post-2008 craft "
            "context."
        ),
        lede=(
            "Qiang material culture is often described through loss and "
            "reconstruction. The craft itself deserves a closer look: geometry, "
            "colour and a deep relationship between clothing and landscape."
        ),
        image="qiang-dark-floral",
        image_caption=(
            "Qiang embroidered panel from the comparative study by Zhang Qiao. "
            "Geometric bands and floral rosettes share one dark ground."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Province", "Sichuan"),
            ("Craft focus", "Embroidery · silver · wood"),
            ("Evidence", "Zhang Qiao 2018 · Xiao 2026"),
        ],
        rail=[
            ("Chinese name", "羌族 (Qiāngzú)"),
            ("Core areas", "Aba, Wenchuan, Maoxian, Lixian"),
            ("Key visual language", "Geometric bands · floral rosettes · strong colour"),
            ("Design caution", "Do not reduce Qiang craft to a disaster narrative"),
        ],
        blocks=[
            lead(
                "Qiang communities live mainly in the mountainous north-west of "
                "Sichuan. Their material culture includes embroidery, silver, "
                "wood construction, foodways and ritual objects. The embroidery "
                "is only one part of that system, but it is a particularly "
                "accessible way to read Qiang ideas of order and abundance."
            ),
            h2("Order and growth"),
            p(
                "The embroidery plate above is built from two visual principles. "
                "Narrow bands of strict geometry provide order; large floral "
                "rosettes introduce growth, colour and asymmetry. The result is "
                "not a decorative compromise. The tension is the design."
            ),
            p(
                "Zhang Qiao’s comparison with Ma Liu embroidery identifies "
                "shared techniques and shared regional conditions, but also "
                "different emphases. Qiang work tends toward colour embroidery "
                "and combines counted-thread structure with flat stitch. "
                "Technique is therefore visible in the pattern’s behaviour: "
                "grids stay tight; flowers open."
            ),
            h2("Compared with Tibetan embroidery"),
            p(
                "The 2026 study by Xiao Qingrui compares Tibetan and Qiang "
                "embroidery in Sichuan across placement, motif, colour, "
                "composition and stitch. The comparison is a reminder that "
                "neighbouring traditions can share materials and markets while "
                "maintaining distinct visual priorities."
            ),
            h2("Craft and place"),
            p(
                "Mountain geography shapes what can be grown, bought and carried. "
                "Materials reach communities through markets, family networks "
                "and, increasingly, e-commerce. A garment photographed in a "
                "village may combine hand-worked elements with factory-made "
                "cloth. That is not corruption; it is how living craft works."
            ),
            h2("After the earthquake"),
            p(
                "The 2008 Wenchuan earthquake caused enormous loss in Qiang "
                "communities and became a turning point for heritage "
                "documentation, reconstruction and craft-based development. "
                "Programmes created new workshops, markets and forms of "
                "visibility. They also created a risk: outsiders can treat Qiang "
                "craft as a symbol of recovery rather than as the work of "
                "specific makers with their own design debates."
            ),
            callout(
                "Verification rule",
                (
                    "This site will not publish a named Qiang master, workshop or "
                    "cooperative without a public source. Names are not "
                    "decoration for a page; they are claims about a real person."
                ),
                "caution",
            ),
            h2("How to look at Qiang embroidery"),
            keypoints(
                "A reading guide",
                [
                    "<strong>Step back:</strong> the overall grid and colour blocks are read before individual stitches.",
                    "<strong>Find the interface:</strong> note where geometric bands meet floral motifs—there is often deliberate contrast.",
                    "<strong>Read the garment:</strong> embroidery placement follows collars, cuffs, aprons and shoes, not a single canvas.",
                    "<strong>Ask about materials:</strong> hand-spun and commercial cloth can coexist in the same piece.",
                ],
            ),
            h2("Start here"),
            link_cards(
                [
                    {
                        "kicker": "Region",
                        "title": "Sichuan: Qiang geometry",
                        "description": "A fuller regional dossier.",
                        "url": "/crafts/embroidery/regions/sichuan/",
                    },
                    {
                        "kicker": "Collection",
                        "title": "One Thread, Four Moves",
                        "description": "Compare counted work, fill and shading.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Buying ethnic embroidery",
                        "description": "Provenance and verification.",
                        "url": "/guides/buying/embroidery/",
                    },
                ]
            ),
        ],
        sources=["zhangqiao2018", "xiao2026"],
        related=[
            {
                "title": "Sichuan: Qiang geometry",
                "url": "/crafts/embroidery/regions/sichuan/",
                "kicker": "Region",
            },
            {
                "title": "One Thread, Four Moves",
                "url": "/collections/four-embroidery-methods/",
                "kicker": "Collection",
            },
            {
                "title": "Hand or machine?",
                "url": "/guides/authenticity/embroidery/",
                "kicker": "Guide",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/ethnic-groups/bai/",
        kind="Ethnic group",
        eyebrow="Ethnic group · 白族",
        title="Bai art and craft",
        seo_title="Bai Art and Craft: Embroidery, Tie-Dye and Material Culture",
        description=(
            "An introduction to Bai art and craft in Yunnan: Heqing embroidery, "
            "flower motifs, graded colour and the wider material landscape of "
            "Dali."
        ),
        lede=(
            "Bai material culture is often represented by tie-dye and "
            "architecture. Embroidery is less visible in English, though the "
            "Heqing material shows a sophisticated grammar of flowers, "
            "butterflies and graded colour."
        ),
        image="bai-blue-peonies",
        image_caption=(
            "Peony embroidery on blue satin, Heqing. Graded silk colours create "
            "the volume of the petals."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Province", "Yunnan"),
            ("Craft focus", "Embroidery · tie-dye · silver"),
            ("Evidence", "Su 2024"),
        ],
        rail=[
            ("Chinese name", "白族 (Báizú)"),
            ("Key area", "Dali Bai Autonomous Prefecture"),
            ("Embroidery focus", "Heqing County"),
            ("Visual language", "Flower gardens · graded colour · applied pattern"),
        ],
        blocks=[
            lead(
                "The Bai are one of Yunnan’s largest ethnic groups, with a "
                "cultural centre around Dali. English travel writing often "
                "reduces Bai craft to blue tie-dye. That is a significant "
                "tradition, but it is not the whole field. Heqing embroidery is "
                "a distinct practice with its own pattern and colour logic."
            ),
            h2("A flower garden in cloth"),
            p(
                "Su Hongyan’s study of Heqing Bai embroidery describes a "
                "repertoire built around peonies, butterflies, birds and other "
                "auspicious plants and creatures. The motifs are often arranged "
                "as vertical sprays: a branch rises, flowers open along it, and a "
                "butterfly or bird anchors the base."
            ),
            p(
                "That vertical garden is different from a single centred flower. "
                "It asks the eye to travel and creates multiple points of colour "
                "within a narrow panel."
            ),
            h2("Graded colour"),
            p(
                "The most distinctive technique in the Heqing material is the "
                "careful sequencing of floss colours. Petals are built from "
                "bands of red, orange-red, rose, pink and white. The result is a "
                "controlled illusion of light."
            ),
            figure(
                "bai-butterfly-spray",
                (
                    "A vertical peony-and-butterfly spray. Colour changes are "
                    "planned as part of the drawing, not added as a final wash."
                ),
            ),
            h2("Pattern and preparation"),
            p(
                "Bai embroiderers may draw the design directly on cloth or use a "
                "cut-paper pattern. Both are documented in the source. The "
                "choice changes the rhythm of repetition: paper supports "
                "consistent copies; direct drawing supports improvisation."
            ),
            h2("Beyond tie-dye"),
            p(
                "Bai tie-dye, centred on Zhoucheng, is a resist-dye tradition. "
                "Embroidery is a different operation. The two can appear in the "
                "same household or even the same outfit, but they should not be "
                "described as one technique. The atlas is building separate "
                "dossiers so the distinction remains clear."
            ),
            callout(
                "A note on “Bai style”",
                (
                    "If a design brief calls for a “Bai pattern,” ask which "
                    "tradition and which object. Heqing floral embroidery, "
                    "Zhoucheng tie-dye and Bai architectural painting are not "
                    "interchangeable pattern libraries."
                ),
                "caution",
            ),
            h2("What to look for"),
            keypoints(
                "A close-reading guide",
                [
                    "<strong>Colour sequence:</strong> count the steps in a petal; a hand-shaded flower usually has a planned ladder.",
                    "<strong>Composition:</strong> look for vertical sprays rather than isolated flower heads.",
                    "<strong>Ground:</strong> strong blue or dark grounds are common and make pale petals lift.",
                    "<strong>Context:</strong> distinguish everyday dress, ceremonial pieces and contemporary design work.",
                ],
            ),
            h2("Start here"),
            link_cards(
                [
                    {
                        "kicker": "Region",
                        "title": "Yunnan: Heqing Bai",
                        "description": "The full regional dossier.",
                        "url": "/crafts/embroidery/regions/yunnan/",
                    },
                    {
                        "kicker": "Technique",
                        "title": "Gradient shading",
                        "description": "How graded floss builds light.",
                        "url": "/crafts/embroidery/techniques/shading/",
                    },
                    {
                        "kicker": "Motif",
                        "title": "Butterfly Mother",
                        "description": "A different butterfly tradition, with a warning about translation.",
                        "url": "/crafts/embroidery/motifs/butterfly-mother/",
                    },
                ]
            ),
        ],
        sources=["su2024", "zhang2019"],
        related=[
            {
                "title": "Yunnan: Heqing Bai",
                "url": "/crafts/embroidery/regions/yunnan/",
                "kicker": "Region",
            },
            {
                "title": "Gradient shading",
                "url": "/crafts/embroidery/techniques/shading/",
                "kicker": "Technique",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/regions/guizhou/",
        kind="Regional dossier",
        eyebrow="Region · Guizhou",
        title="Xijiang and the Qiandongnan pattern field",
        seo_title="Miao Embroidery in Xijiang, Guizhou: Patterns and Techniques",
        description=(
            "A source-led guide to Miao embroidery in Xijiang, Qiandongnan: "
            "pattern subjects, mirroring, festival dress and the techniques "
            "documented by Luo Xingmei."
        ),
        lede=(
            "Xijiang is often reduced to a photograph of silver and crowded "
            "festival dress. The embroidery deserves its own attention: it is "
            "a disciplined system of mirroring, scale and colour worked across "
            "garments and panels."
        ),
        image="miao-family-panel",
        image_caption=(
            "“Family portrait” pattern from Xijiang. Repeated human figures and "
            "butterfly-like forms create a field of relations rather than a "
            "single centre."
        ),
        image_position="50% 45%",
        meta=[
            ("Updated", UPDATED),
            ("Province", "Guizhou"),
            ("County", "Leishan · Xijiang"),
            ("Evidence", "Luo 2012 · Yang 2008"),
        ],
        rail=[
            ("Peoples in focus", "Miao"),
            ("Key materials", "Silk floss, cotton, dark ground cloth"),
            ("Motif families", "Dragon, butterfly, bird, fish, flowers, ancestor figures"),
            ("Reading focus", "Mirroring, field composition, festival dress"),
        ],
        blocks=[
            lead(
                "The Xijiang material in this project comes from Luo Xingmei’s "
                "study of Miao embroidery patterns in southeastern Guizhou and "
                "Yang Tao’s technical study of Qiandongnan embroidery. The two "
                "sources complement each other: one concentrates on what the "
                "patterns depict, the other on how the surfaces are made."
            ),
            h2("Where the material sits"),
            p(
                "Xijiang is a Miao village in Leishan County, Qiandongnan Miao "
                "and Dong Autonomous Prefecture. The surrounding region has a "
                "dense and varied textile culture, with different garment forms "
                "and embroidery dialects from valley to valley. Treating “Miao "
                "embroidery” as one style flattens that variation."
            ),
            p(
                "The plates in this dossier document one local field. They show "
                "dark grounds, saturated floss and tightly mirrored composition. "
                "The figures are not isolated illustrations: they are organized "
                "into grids that reward sustained looking."
            ),
            h2("Pattern subjects"),
            p(
                "Luo identifies a recurring repertoire: dragon, bird, fish, "
                "bronze drum, flower, butterfly and scenes that recall historical "
                "or mythic narratives. The terms are useful as a map, but the "
                "important feature is combination. A dragon may appear with a "
                "rider; a butterfly may become part of a repeated human figure; "
                "a floral border may close a scene of animals."
            ),
            figure(
                "miao-red-dragon",
                (
                    "“Festival” panel. A human rider, a pink dragon, paired "
                    "birds, bats and flowers occupy one red field. The image is "
                    "built through symmetry, but the symmetry is flexible rather "
                    "than mechanical."
                ),
            ),
            h2("Compositional habits"),
            keypoints(
                "What to notice",
                [
                    "<strong>Mirroring:</strong> repeated forms balance one another without becoming identical copies.",
                    "<strong>Scale shifting:</strong> a small animal can sit beside a human figure at the same visual weight.",
                    "<strong>Enclosure:</strong> borders and frames turn a scene into a field.",
                    "<strong>Colour rhythm:</strong> red, pink, blue, green and yellow are distributed to keep the eye moving.",
                ],
            ),
            h2("Techniques"),
            p(
                "Luo’s study lists a large technical repertoire, including flat "
                "satin filling, counted-thread work, chain stitch, appliqué, "
                "split-thread work and horsehair embroidery. These are not all "
                "present in every garment. The range matters because it shows "
                "that the “pattern” is not a drawing applied to cloth; it is the "
                "result of several material operations."
            ),
            p(
                "Yang Tao describes the technical differences between these "
                "families in detail: flat fills, counted patterns, raised "
                "cord-like stitches, applied cloth, and metallic or pellet "
                "additions. The surface can therefore change from matte to "
                "reflective within a single motif."
            ),
            h2("Dress and festival use"),
            p(
                "Many of the most elaborate pieces are festival or ceremonial "
                "garments rather than everyday workwear. That does not make them "
                "less practical. The embroidery reinforces seams and edges, "
                "stiffens panels and participates in the display of family and "
                "community status."
            ),
            callout(
                "A note on “meaning”",
                (
                    "It is tempting to say that every Xijiang motif encodes a "
                    "specific historical event or ancestor. The sources are more "
                    "careful: motifs can carry mythic, auspicious or historical "
                    "associations, and local interpretation varies. Do not "
                    "invent a sentence-by-sentence reading."
                ),
                "caution",
            ),
            h2("Read next"),
            link_cards(
                [
                    {
                        "kicker": "Technique",
                        "title": "Split-thread work",
                        "description": "The fine-filament technique central to many Miao fills.",
                        "url": "/crafts/embroidery/techniques/split-thread/",
                    },
                    {
                        "kicker": "Motif",
                        "title": "Butterfly Mother",
                        "description": "A guide to the mythic figure and its many visual forms.",
                        "url": "/crafts/embroidery/motifs/butterfly-mother/",
                    },
                    {
                        "kicker": "Ethnic group",
                        "title": "Miao art and craft",
                        "description": "The broader craft matrix behind this regional study.",
                        "url": "/ethnic-groups/miao/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "yang2008", "li2023"],
        related=[
            {
                "title": "Miao art and craft",
                "url": "/ethnic-groups/miao/",
                "kicker": "Ethnic group",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
            {
                "title": "Hunan: edge-led compositions",
                "url": "/crafts/embroidery/regions/hunan/",
                "kicker": "Region",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/regions/hunan/",
        kind="Regional dossier",
        eyebrow="Region · Hunan",
        title="Western Hunan’s edge-led compositions",
        seo_title="Miao Embroidery in Western Hunan: Form and Pattern",
        description=(
            "A guide to western Hunan Miao dress embroidery: collars, bands, "
            "floral and dragon motifs, and the formal language documented by "
            "Zhou Jinjuan."
        ),
        lede=(
            "In western Hunan, embroidery often works at the edge. Collars, "
            "cuffs and hems become the primary fields, and the body’s seams "
            "provide the composition."
        ),
        image="xiangxi-collar",
        image_caption=(
            "Floral band from western Hunan Miao dress. The large blossom row "
            "is framed by a strict geometric edge."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Province", "Hunan"),
            ("Peoples in focus", "Miao"),
            ("Evidence", "Zhou 2016"),
        ],
        rail=[
            ("Regional frame", "Xiangxi"),
            ("Typical carriers", "Collar, cuff, hem, sleeve band"),
            ("Motif families", "Flower, bird, dragon, butterfly, geometric"),
            ("Reading focus", "Edge composition and saturated colour"),
        ],
        blocks=[
            lead(
                "Zhou Jinjuan’s study of western Hunan Miao dress treats "
                "embroidery as a formal language: motif, composition, colour and "
                "carrier all contribute to meaning. The result is not a flat "
                "pattern but a system of edges and bands that follows the body."
            ),
            h2("The edge as field"),
            p(
                "A central image is usually read first. A border is read in "
                "motion: at the wrist, around the neck, along the hem. The same "
                "floral motif looks different when it is repeated around a "
                "circular opening than when it is isolated on a square panel."
            ),
            p(
                "The plate above shows how much can happen in a narrow band. "
                "Large blossoms sit in a row; leaves create rhythm; a geometric "
                "border closes the composition. The colours are not harmonized "
                "into a muted palette. They are kept distinct so that each "
                "flower reads at a glance."
            ),
            h2("The visual language"),
            table(
                ["Element", "Tendency in the source material", "Why it matters"],
                [
                    [
                        "Colour",
                        "Saturated reds, pinks, blues and greens, often on dark cloth",
                        "Keeps motifs legible at a distance and in low indoor light",
                    ],
                    [
                        "Composition",
                        "Dense but ordered; central forms supported by borders",
                        "Turns a garment opening into a designed frame",
                    ],
                    [
                        "Motifs",
                        "Floral spray, paired birds, dragon, butterfly, geometric bands",
                        "Connects auspicious imagery with local decorative habit",
                    ],
                    [
                        "Carrier",
                        "Collar, cuff, sleeve band and hem",
                        "The body determines the scale and repeat",
                    ],
                ],
                "A formal reading, not a universal symbolic code.",
            ),
            h2("Dragon faces and floral rhythm"),
            p(
                "Dragon imagery in western Hunan can be fierce and frontal: a "
                "face built from overlapping planes, with a curling mane or "
                "scrolling cloud forms. It sits in contrast to the floral rows, "
                "which offer rhythm rather than confrontation."
            ),
            figure(
                "xiangxi-dragon-detail",
                (
                    "Dragon detail in red, blue and green. The face is built from "
                    "overlapping embroidered planes rather than a single outline."
                ),
            ),
            h2("Materials and making"),
            p(
                "The plate archive shows silk floss, cotton grounds and a "
                "variety of stitches. Some areas read as smooth fills; others as "
                "outline, satin or count-work. Where a pattern is built across "
                "different stitch families, do not force a single name onto the "
                "whole object."
            ),
            h2("Reading with care"),
            p(
                "The fact that a motif looks “auspicious” does not tell you what "
                "it meant to a specific wearer. Zhou’s analysis is strongest when "
                "it connects visual structure to documented dress use and local "
                "narrative. We follow that method rather than offering a "
                "dictionary of symbols."
            ),
            callout(
                "Look at the reverse",
                (
                    "Many edge bands were embroidered before assembly. On the "
                    "reverse, you may see a complete floral row that was later "
                    "joined into a circular collar. That is evidence of making "
                    "order, and often more informative than a generic style label."
                ),
                "note",
            ),
            h2("Read next"),
            link_cards(
                [
                    {
                        "kicker": "Object",
                        "title": "Embroidered collar",
                        "description": "A close reading of the garment edge.",
                        "url": "/crafts/embroidery/objects/embroidered-collar/",
                    },
                    {
                        "kicker": "Technique",
                        "title": "Satin-stitch filling",
                        "description": "The fill logic behind many floral bands.",
                        "url": "/crafts/embroidery/techniques/satin-stitch/",
                    },
                    {
                        "kicker": "Ethnic group",
                        "title": "Miao art and craft",
                        "description": "Textiles, silver and motifs in comparative view.",
                        "url": "/ethnic-groups/miao/",
                    },
                ]
            ),
        ],
        sources=["zhou2016", "luo2012"],
        related=[
            {
                "title": "Embroidered collar",
                "url": "/crafts/embroidery/objects/embroidered-collar/",
                "kicker": "Object",
            },
            {
                "title": "Guizhou: Xijiang",
                "url": "/crafts/embroidery/regions/guizhou/",
                "kicker": "Region",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/regions/fujian/",
        kind="Regional dossier",
        eyebrow="Region · Fujian",
        title="Hui'an dress and coastal workwear",
        seo_title="Hui'an Women's Embroidery and Dress in Fujian",
        description=(
            "Hui'an women's dress and embroidery: short jackets, wide trousers, "
            "border composition and the coastal working context documented by "
            "Zhang Yunfan."
        ),
        lede=(
            "Hui'an women’s dress is easy to recognise from a distance and easy "
            "to misread up close. The silhouette belongs to a working life; the "
            "embroidery belongs to a precise local grammar of borders."
        ),
        image="huian-green-vest",
        image_caption=(
            "Green waistcoat with pale embroidered edging. The garment is cut "
            "short; its decorative work concentrates at the openings."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Province", "Fujian"),
            ("Community", "Hui'an women"),
            ("Evidence", "Zhang 2019"),
        ],
        rail=[
            ("Region", "Hui'an County, Fujian"),
            ("Garment logic", "Short top, wide trousers, head covering"),
            ("Technique focus", "Appliqué, satin stitch, knotted and corded work"),
            ("Reading focus", "Silhouette, border, wear"),
        ],
        blocks=[
            lead(
                "Zhang Yunfan’s 2019 study documents Hui'an women’s garments as "
                "both labour clothing and a highly developed visual system. The "
                "short jacket, wide trousers and head covering are not a "
                "costume invented for display; they developed in a coastal "
                "environment where movement, weather and work mattered."
            ),
            h2("A silhouette shaped by work"),
            p(
                "The sources describe garments that became shorter and easier "
                "to move in, with wide trousers that could be folded up at the "
                "water’s edge. That practical description should not be treated "
                "as an explanation for every aesthetic choice. It does, however, "
                "explain why the decorative emphasis falls at the edges and "
                "openings rather than across a large, loose field."
            ),
            p(
                "The vest above is a good example. Most of its surface is plain. "
                "The embroidery is concentrated at the hem, front opening and "
                "armholes, where a garment is seen most often and where edges "
                "need protection."
            ),
            h2("The border as a design unit"),
            p(
                "Hui'an borders are often narrow and dense. They may combine "
                "applied silk, satin fill, corded stitch and small geometric "
                "repeats. The stack of bands in the plate archive shows how "
                "much variation can be produced within a narrow strip."
            ),
            figure(
                "huian-textile-stack",
                (
                    "A stack of decorated bands. Each band solves the same "
                    "problem—how to finish an edge—with a different rhythm."
                ),
            ),
            h2("Motifs"),
            p(
                "The study records floral, bird, butterfly, geometric and "
                "auspicious motifs. Many are small enough to be read only at "
                "close range. That scale is not a weakness. It rewards the "
                "wearer’s companions and the maker’s own attention rather than "
                "a distant audience."
            ),
            figure(
                "huian-pale-set",
                (
                    "Pale silk appliqué patches with butterfly and flower "
                    "embroidery. The cut shape is as important as the stitched "
                    "line."
                ),
            ),
            h2("Stitch vocabulary"),
            p(
                "Zhang’s study lists more than twenty stitch and technique "
                "variants, including flat stitching in several directions, "
                "knotted stitches, corded outlines and appliqué. The technical "
                "range is useful evidence against the idea that “ethnic "
                "embroidery” is a single craft."
            ),
            h2("What to look for"),
            keypoints(
                "A close-reading checklist",
                [
                    "<strong>Short body:</strong> proportion is part of the style; do not judge it as a cut-down version of a long jacket.",
                    "<strong>Border density:</strong> the edge usually carries the strongest colour and the smallest motifs.",
                    "<strong>Repetition:</strong> identical units are often made separately and joined; small differences are evidence of hand work.",
                    "<strong>Repair:</strong> coastal workwear is exposed to salt, sun and friction; honest wear is part of the object.",
                ],
            ),
            callout(
                "Not a frozen costume",
                (
                    "The Hui'an material documents a living dress tradition. "
                    "Modern photographs and fashion adaptations may show new "
                    "colours and silhouettes. Ask whether a garment is traditional "
                    "workwear, festival dress, a stage costume or a contemporary "
                    "design."
                ),
                "caution",
            ),
            h2("Read next"),
            link_cards(
                [
                    {
                        "kicker": "Technique",
                        "title": "Paper-mould appliqué",
                        "description": "How cut shapes organise border composition.",
                        "url": "/crafts/embroidery/techniques/paper-mold/",
                    },
                    {
                        "kicker": "Object",
                        "title": "Embroidered sleeve panel",
                        "description": "A small field for repeat and variation.",
                        "url": "/crafts/embroidery/objects/embroidered-sleeve-panel/",
                    },
                    {
                        "kicker": "Collection",
                        "title": "One Thread, Four Moves",
                        "description": "Put Hui'an appliqué beside other ways of building a surface.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                ]
            ),
        ],
        sources=["zhang2019", "luo2012"],
        related=[
            {
                "title": "Paper-mould appliqué",
                "url": "/crafts/embroidery/techniques/paper-mold/",
                "kicker": "Technique",
            },
            {
                "title": "Embroidered collar",
                "url": "/crafts/embroidery/objects/embroidered-collar/",
                "kicker": "Object",
            },
            {
                "title": "One Thread, Four Moves",
                "url": "/collections/four-embroidery-methods/",
                "kicker": "Collection",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/regions/guangdong/",
        kind="Regional dossier",
        eyebrow="Region · Guangdong",
        title="Chaozhou’s raised ceremonial gold",
        seo_title="Chaozhou Embroidery: Raised Goldwork and Its Uses",
        description=(
            "Chaozhou embroidery explained: padded goldwork, couched metallic "
            "thread, ceremonial red grounds and the patterns documented by Shi "
            "Xiaofeng."
        ),
        lede=(
            "Chaozhou embroidery is built for low light and ceremony. Padded "
            "motifs and couched metallic thread turn the surface into a low "
            "relief, while red grounds make the gold appear to burn."
        ),
        image="chaozhou-gold-dragon",
        image_caption=(
            "Raised goldwork dragon. The motif sits above the ground; its scales "
            "and curls are built by padding, couching and layered metallic thread."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Region", "Chaozhou, Guangdong"),
            ("Key technique", "Padded goldwork / 钉金垫高"),
            ("Evidence", "Shi 2017"),
        ],
        rail=[
            ("Chinese", "潮绣 (Cháoxiù)"),
            ("Contexts", "Temple, procession, opera, wedding"),
            ("Key motifs", "Dragon, phoenix, figures, flowers, auspicious objects"),
            ("Reading focus", "Height, shadow and metallic reflection"),
        ],
        blocks=[
            lead(
                "The first thing to understand about Chaozhou embroidery is that "
                "it is usually meant to be seen from below and at a distance. A "
                "temple banner or opera robe had to compete with smoke, candle "
                "light, crowds and architectural shadow. Flat colour was not "
                "enough."
            ),
            h2("Relief before line"),
            p(
                "Shi Xiaofeng’s study describes padding as a defining feature of "
                "Chaozhou work. The maker builds a raised core with paper, cotton "
                "or another padding material, then covers it with metallic or "
                "silk thread. In the most sculptural examples, a dragon’s scales "
                "can be made as overlapping units that lift from the ground."
            ),
            p(
                "This means the drawing is not simply filled in. It is constructed "
                "in layers. A viewer should look at the profile of the motif, not "
                "only at its outline."
            ),
            h2("Gold, red and occasion"),
            p(
                "The palette is deliberately assertive. Red and gold dominate "
                "many ceremonial textiles, but the source material also records "
                "blue, green, pink and violet floss. The metallic thread is not "
                "always the whole image; it often supplies structure, border or "
                "highlight around a painted-colour field."
            ),
            figure(
                "chaozhou-gold-phoenix",
                (
                    "Couched gold phoenix. The gold follows the bird’s anatomy, "
                    "while a second, finer thread holds it down."
                ),
            ),
            h2("Pattern subjects"),
            p(
                "Dragon and phoenix are central, but the repertoire is wider: "
                "figures, flowers, birds, auspicious objects, narrative scenes "
                "and theatrical subjects. Many motifs are shared with wood "
                "carving, temple painting and ceramics, which is one reason "
                "Chaozhou visual culture feels so coherent."
            ),
            figure(
                "chaozhou-red-figures",
                (
                    "A figure scene on red ground. The theatrical energy comes "
                    "from posture and spacing as much as from the gold."
                ),
            ),
            h2("How to read a piece"),
            keypoints(
                "Five-minute examination",
                [
                    "<strong>Look across the surface:</strong> does the light break into a distinct silhouette or remain flat?",
                    "<strong>Find the padding:</strong> a raised motif casts a small shadow along one edge.",
                    "<strong>Check the gold:</strong> couched metallic thread should follow a drawn route and be held by visible finer stitches.",
                    "<strong>Read the border:</strong> Chaozhou compositions often spend as much care on the frame as on the centre.",
                    "<strong>Ask the use:</strong> temple hanging, opera costume, wedding textile and tourist piece have different construction demands.",
                ],
            ),
            callout(
                "The weight of ceremony",
                (
                    "A red-and-gold surface is not automatically “festive” in a "
                    "generic sense. In Chaozhou material, the palette is tied to "
                    "specific settings: temples, processions, theatrical "
                    "performance and family rites. Describe the setting before "
                    "you describe the mood."
                ),
                "caution",
            ),
            h2("The living context"),
            p(
                "Chaozhou embroidery has been absorbed into tourism and "
                "contemporary fashion, but the source material is strongest when "
                "it keeps the ceremonial world in view. An embroidered dragon "
                "made for a temple and a gold dragon printed on a cushion cover "
                "are not evidence of the same practice."
            ),
            h2("Read next"),
            link_cards(
                [
                    {
                        "kicker": "Motif",
                        "title": "The phoenix motif",
                        "description": "How the bird changes in goldwork and silk fill.",
                        "url": "/crafts/embroidery/motifs/phoenix/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Hand or machine?",
                        "description": "Reading raised goldwork on the front and back.",
                        "url": "/guides/authenticity/embroidery/",
                    },
                    {
                        "kicker": "Craft",
                        "title": "Embroidery",
                        "description": "Return to the broader dossier.",
                        "url": "/crafts/embroidery/",
                    },
                ]
            ),
        ],
        sources=["shi2017"],
        related=[
            {
                "title": "Phoenix motif",
                "url": "/crafts/embroidery/motifs/phoenix/",
                "kicker": "Motif",
            },
            {
                "title": "Hand or machine?",
                "url": "/guides/authenticity/embroidery/",
                "kicker": "Guide",
            },
            {
                "title": "Embroidery",
                "url": "/crafts/embroidery/",
                "kicker": "Craft dossier",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/regions/sichuan/",
        kind="Regional dossier",
        eyebrow="Region · Sichuan",
        title="Qiang geometry and renewal",
        seo_title="Qiang Embroidery in Sichuan: Patterns, Colour and Context",
        description=(
            "Qiang embroidery in Sichuan: geometric structure, floral colour, "
            "Tibetan comparisons and the post-disaster craft economy."
        ),
        lede=(
            "Qiang embroidery is often described as bold and geometric. The "
            "description is not wrong, but it misses the way strict bands and "
            "generous flower forms are used together."
        ),
        image="qiang-dark-floral",
        image_caption=(
            "Qiang embroidered panel, Sichuan. Geometric borders sit directly "
            "above a field of large rosettes."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Province", "Sichuan"),
            ("Peoples in focus", "Qiang · Tibetan comparison"),
            ("Evidence", "Zhang Qiao 2018 · Xiao Qingrui 2026"),
        ],
        rail=[
            ("Region", "Aba · Wenchuan · Maoxian · Lixian"),
            ("Common carriers", "Aprons, collars, cuffs, shoes, headwear"),
            ("Key motif language", "Geometric bands · floral rosettes · clouds"),
            ("Reading focus", "Grid, interspace and colour rhythm"),
        ],
        blocks=[
            lead(
                "The Qiang material in this project comes from comparative "
                "studies of Qiang and Ma Liu embroidery, and of Qiang and "
                "Tibetan embroidery in Sichuan. Both treat Qiang work as a "
                "living regional system rather than a style category."
            ),
            h2("A geometry that breathes"),
            p(
                "The panel above places a tight geometric strip above a field of "
                "large floral rosettes. The two systems do not blend. They remain "
                "visually distinct, and that distinction is part of the design. "
                "The grid gives order; the flower introduces growth and colour."
            ),
            p(
                "Zhang Qiao notes that Qiang embroidery tends toward colour "
                "embroidery and uses both counted-thread and flat-stitch "
                "techniques. The technical mix explains the visual character: "
                "counted work produces strong diagonal and grid structures, "
                "while flat fills allow the soft, rounded floral forms."
            ),
            h2("Compared with Tibetan embroidery"),
            p(
                "Xiao Qingrui’s comparative study of Tibetan and Qiang "
                "embroidery in Sichuan examines placement, motif, colour, "
                "composition and stitching. The comparison is useful because "
                "the two traditions share a region but do not collapse into one "
                "another. Similar materials and shared markets do not erase "
                "different visual priorities."
            ),
            h2("What to look for"),
            keypoints(
                "A visual checklist",
                [
                    "<strong>Band structure:</strong> repeated geometric rows often frame or divide the field.",
                    "<strong>Colour contrast:</strong> strong dark grounds make bright pinks, greens and yellows read as separate notes.",
                    "<strong>Asymmetry inside symmetry:</strong> motifs may follow a grid while individual flowers vary in colour or scale.",
                    "<strong>Placement:</strong> the embroidery is designed for a wearable edge, not a flat frame.",
                ],
            ),
            h2("After 2008"),
            p(
                "The Wenchuan earthquake of 2008 devastated many Qiang "
                "communities and brought international attention to their "
                "cultural heritage. Reconstruction and craft-development "
                "programmes created new markets, workshops and training routes. "
                "That attention has been valuable, but it also makes it easy for "
                "outsiders to treat Qiang craft as a recovery narrative rather "
                "than a living practice with internal debates."
            ),
            callout(
                "Respect the maker’s name",
                (
                    "If a page names a specific workshop, designer or "
                    "cooperative, the name should come from a verifiable source. "
                    "Do not invent a master or blur several makers into a "
                    "generic “Qiang artisan.”"
                ),
                "caution",
            ),
            h2("Read next"),
            link_cards(
                [
                    {
                        "kicker": "Ethnic group",
                        "title": "Qiang art and craft",
                        "description": "The broader material and social context.",
                        "url": "/ethnic-groups/qiang/",
                    },
                    {
                        "kicker": "Collection",
                        "title": "One Thread, Four Moves",
                        "description": "Place Qiang counted work beside other stitch systems.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Buying ethnic embroidery",
                        "description": "Questions about provenance, materials and repair.",
                        "url": "/guides/buying/embroidery/",
                    },
                ]
            ),
        ],
        sources=["zhangqiao2018", "xiao2026"],
        related=[
            {
                "title": "Qiang art and craft",
                "url": "/ethnic-groups/qiang/",
                "kicker": "Ethnic group",
            },
            {
                "title": "One Thread, Four Moves",
                "url": "/collections/four-embroidery-methods/",
                "kicker": "Collection",
            },
            {
                "title": "Buying ethnic embroidery",
                "url": "/guides/buying/embroidery/",
                "kicker": "Guide",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/regions/yunnan/",
        kind="Regional dossier",
        eyebrow="Region · Yunnan",
        title="Heqing Bai florals and shaded colour",
        seo_title="Heqing Bai Embroidery in Yunnan: Motifs and Shading",
        description=(
            "Heqing Bai embroidery in Yunnan: peonies, butterflies, graded silk "
            "colour and the pattern vocabulary documented by Su Hongyan."
        ),
        lede=(
            "Heqing Bai embroidery is built from flower, bird and butterfly "
            "forms, but its most distinctive decision is colour: petals are "
            "shaded in controlled stages so that flat cloth appears lit."
        ),
        image="bai-blue-peonies",
        image_caption=(
            "Peonies and clouds on bright blue satin, Heqing. The petals pass "
            "from deep red to white through several distinct pinks."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Province", "Yunnan"),
            ("Place", "Heqing County · Dali"),
            ("Evidence", "Su 2024"),
        ],
        rail=[
            ("People in focus", "Bai"),
            ("Common motifs", "Peony, butterfly, bird, pomegranate, bat"),
            ("Key visual trait", "Graded colour / 晕色"),
            ("Carriers", "Garment, children's wear, household textiles"),
        ],
        blocks=[
            lead(
                "Su Hongyan’s study of Heqing Bai embroidery treats pattern as "
                "both visual form and cultural memory. The most useful lesson for "
                "an English reader is that colour is not decoration added at the "
                "end. It is the structure that makes a flower legible."
            ),
            h2("The floral world"),
            p(
                "Peonies dominate, but they are rarely alone. Butterflies, birds, "
                "fruit and cloud forms create a small garden around them. The "
                "arrangement is often vertical, as if a branch were rising "
                "through the cloth."
            ),
            figure(
                "bai-butterfly-spray",
                (
                    "A vertical peony-and-butterfly spray. The butterfly anchors "
                    "the base; the flowers move upward."
                ),
            ),
            h2("Colour as construction"),
            p(
                "The study describes a characteristic gradient: red moves toward "
                "orange-red, rose and pink, then into white; greens pass through "
                "several values. This sequence creates the curve of a petal or "
                "leaf without drawing a hard outline."
            ),
            p(
                "The key word is sequence. A printed gradient may produce a "
                "smooth transition, but it does not show the stitched decisions "
                "that built it. On the reverse, the order of threads and the "
                "direction of work remain visible."
            ),
            figure(
                "bai-peony-spray",
                (
                    "A second field plate. Compare the spacing: a narrow panel "
                    "forces the eye upward and changes how the same motif reads."
                ),
            ),
            h2("Pattern preparation"),
            p(
                "Bai embroiderers may draw directly on the cloth or prepare a "
                "paper pattern. The study documents both approaches. The choice "
                "affects the degree of repetition: a prepared pattern allows "
                "complex shapes to be repeated, while direct drawing permits "
                "improvisation."
            ),
            h2("What to look for"),
            keypoints(
                "Reading Heqing Bai embroidery",
                [
                    "<strong>Petal sequence:</strong> look for three or more colour steps, not a simple light-dark pair.",
                    "<strong>Direction:</strong> stitches follow the petals’ curvature; a flat fill looks less dimensional.",
                    "<strong>Ground:</strong> saturated blue, black or red grounds make the flowers luminous.",
                    "<strong>Motif ecology:</strong> flowers are usually part of a garden composition with insects, birds or clouds.",
                ],
            ),
            callout(
                "Modern translation",
                (
                    "Contemporary designers often extract a Bai flower and flatten "
                    "it into a repeated vector. That can work, but the translation "
                    "should acknowledge what is lost: the graded colour, the "
                    "stitch direction and the specific garment context."
                ),
                "note",
            ),
            h2("Read next"),
            link_cards(
                [
                    {
                        "kicker": "Technique",
                        "title": "Gradient shading",
                        "description": "The method behind the petal sequence.",
                        "url": "/crafts/embroidery/techniques/shading/",
                    },
                    {
                        "kicker": "Ethnic group",
                        "title": "Bai art and craft",
                        "description": "Embroidery beside tie-dye, silver and architecture.",
                        "url": "/ethnic-groups/bai/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Hand or machine?",
                        "description": "Read tone behaviour and the reverse before judging.",
                        "url": "/guides/authenticity/embroidery/",
                    },
                ]
            ),
        ],
        sources=["su2024", "zhang2019"],
        related=[
            {
                "title": "Bai art and craft",
                "url": "/ethnic-groups/bai/",
                "kicker": "Ethnic group",
            },
            {
                "title": "Gradient shading",
                "url": "/crafts/embroidery/techniques/shading/",
                "kicker": "Technique",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/objects/embroidered-collar/",
        kind="Object",
        eyebrow="Object · Collar",
        title="Embroidered collar",
        seo_title="Reading an Embroidered Chinese Ethnic Collar",
        description=(
            "How to read an embroidered collar: its frame, wear, stitch "
            "placement and relationship to the body, with a western Hunan "
            "Miao example."
        ),
        lede=(
            "A collar is a garment’s first frame. It meets the face, closes the "
            "body and takes the wear that a display panel never receives. "
            "Embroidery here has to function as edge, protection and display at "
            "once."
        ),
        image="xiangxi-collar",
        image_caption=(
            "Embroidered collar or neck band from western Hunan, with large "
            "purple-pink blossoms, green leaves and a geometric edge."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Object type", "Garment edge"),
            ("Evidence", "Zhou 2016 · Luo 2012"),
        ],
        rail=[
            ("Typical position", "Neck opening, shoulder yoke or attached band"),
            ("Visible from", "Front and often back"),
            ("Reading focus", "Edge, repeat, wear, reverse"),
            ("Meaning caution", "Varies by community and garment"),
        ],
        blocks=[
            lead(
                "The collar is a useful object to begin with because it is so "
                "deliberately placed. It sits at the meeting point of face, "
                "clothing and gesture. The embroidery is not framed for a wall; "
                "it is framed for movement, conversation and weather."
            ),
            h2("Why the collar matters"),
            p(
                "On many Chinese ethnic garments, the neck opening is the most "
                "concentrated field of ornament. It can concentrate colour near "
                "the face, reinforce a structural seam, or mark a difference "
                "between everyday and ceremonial dress. But those functions do "
                "not always coincide. A decorative band may also protect a "
                "fragile edge; a protective edge may become the place where a "
                "maker shows skill."
            ),
            p(
                "The plate above shows this double role clearly. The floral "
                "motif is generous and lively, while the narrow geometric border "
                "is doing structural work. One reading does not cancel the other."
            ),
            h2("How to look at it"),
            steps(
                [
                    {
                        "title": "Start with the opening",
                        "text": (
                            "Is the collar a separate piece, a folded extension "
                            "of the garment, or a band attached to a yoke? The "
                            "construction changes how the embroidery sits."
                        ),
                    },
                    {
                        "title": "Follow the border",
                        "text": (
                            "Trace the edge with your eye. A border often has "
                            "its own repeat, independent of the central motif."
                        ),
                    },
                    {
                        "title": "Read orientation",
                        "text": (
                            "Is the pattern designed to be seen by the wearer, "
                            "by someone facing them, or from a distance? The "
                            "answer may differ across front and back."
                        ),
                    },
                    {
                        "title": "Check the wear",
                        "text": (
                            "Friction at the neck, fading at folds and repairs "
                            "near the opening are evidence of use. They can also "
                            "help distinguish an old garment from a new "
                            "decorative panel."
                        ),
                    },
                    {
                        "title": "Turn it over",
                        "text": (
                            "The reverse shows whether the collar was embroidered "
                            "before or after assembly, and whether the design "
                            "was worked in one sequence."
                        ),
                    },
                ]
            ),
            h2("The floral grammar"),
            p(
                "Zhou Jinjuan’s study of western Hunan Miao dress treats floral "
                "bands as compositional structures rather than isolated symbols. "
                "The flowers above are arranged as a horizontal garden: each "
                "blossom has its own colour centre, while leaves and stems tie "
                "the row together. The geometric border below acts as a second "
                "rhythm."
            ),
            p(
                "This is a common strategy across textile traditions: a large, "
                "organic motif supplies variation; a narrow geometric band "
                "supplies control. Removing either one weakens the design."
            ),
            figure(
                "xiangxi-flower-band",
                (
                    "A narrow floral band. At this scale, the repeat is read "
                    "quickly; individual stitches matter less than the rhythm."
                ),
            ),
            h2("What not to assume"),
            p(
                "A flower is not automatically a fertility symbol; a butterfly "
                "is not automatically the soul. Meanings are local and "
                "situational. The safe interpretation is structural: the "
                "embroidery marks a boundary, concentrates attention and carries "
                "a particular community’s visual habits."
            ),
            callout(
                "A question for sellers",
                (
                    "Ask whether the collar was removed from a garment, made for "
                    "sale, or reconstructed from fragments. The answer affects "
                    "both interpretation and conservation. Do not ask the object "
                    "to carry a story it cannot prove."
                ),
                "caution",
            ),
            h2("Care and display"),
            p(
                "Textiles hate prolonged direct light. If a collar is framed, "
                "use UV-filtering glazing, rotate it off display and support the "
                "full shape rather than hanging it from a single point. Keep "
                "metallic threads away from damp; moisture accelerates corrosion."
            ),
            h2("Related"),
        ],
        sources=["zhou2016", "luo2012", "zhang2019"],
        related=[
            {
                "title": "Embroidered sleeve panel",
                "url": "/crafts/embroidery/objects/embroidered-sleeve-panel/",
                "kicker": "Object",
            },
            {
                "title": "Hunan: edge-led compositions",
                "url": "/crafts/embroidery/regions/hunan/",
                "kicker": "Region",
            },
            {
                "title": "Paper-mould appliqué",
                "url": "/crafts/embroidery/techniques/paper-mold/",
                "kicker": "Technique",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/objects/embroidered-sleeve-panel/",
        kind="Object",
        eyebrow="Object · Sleeve panel",
        title="Embroidered sleeve panel",
        seo_title="Embroidered Sleeve Panels in Miao Dress",
        description=(
            "How to read an embroidered sleeve or cuff panel: scale, repeat, "
            "stitch direction and the relationship between garment and motif."
        ),
        lede=(
            "A sleeve panel is a small, repeatable field. It lies close to the "
            "hand, survives friction and sits in the wearer’s peripheral vision. "
            "That makes it one of the best places to study how a maker varies a "
            "motif."
        ),
        image="miao-flower-panel",
        image_caption=(
            "Floral medallion on dark cloth from Xijiang. This plate shows a "
            "motif scale often adapted for sleeve or cuff panels."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Object type", "Garment panel"),
            ("Evidence", "Luo 2012 · Yang 2008"),
        ],
        rail=[
            ("Typical position", "Sleeve opening, cuff or outer arm"),
            ("Scale", "Small enough to repeat, large enough to improvise"),
            ("Reading focus", "Direction, repeat, wear at the hand"),
            ("Common materials", "Dark silk or cotton, coloured floss"),
        ],
        blocks=[
            lead(
                "The sleeve panel is where a complex visual system becomes "
                "portable. A maker can repeat a successful unit, change its "
                "colour, reverse it, or combine it with a border. The panel is "
                "therefore a record of decisions made within a tradition rather "
                "than a simple sample of that tradition."
            ),
            h2("A field within a field"),
            p(
                "The image above isolates a floral medallion and its surrounding "
                "border. The composition is dense, but it is not unstructured. "
                "A central flower supplies the anchor; curling stems create "
                "movement; the border closes the field. A sleeve panel often "
                "uses the same logic on a smaller scale."
            ),
            p(
                "The closer a decorative panel sits to the hand, the more likely "
                "the wearer or maker will touch and repair it. Look for shine at "
                "the cuff edge, small repairs, and reinforcement stitches that "
                "are not part of the original design."
            ),
            h2("How the motif is built"),
            keypoints(
                "Four visual operations",
                [
                    "<strong>Anchor:</strong> a central rosette or paired figure stops the eye.",
                    "<strong>Expand:</strong> stems, clouds or scrolling forms carry the eye outward.",
                    "<strong>Repeat:</strong> a smaller unit returns at the edge or in the field.",
                    "<strong>Close:</strong> a smooth or geometric border makes the field legible as a unit.",
                ],
            ),
            h2("The reverse tells the sequence"),
            p(
                "Sleeve panels are often worked before the garment is assembled. "
                "That means the reverse may show a continuous composition that "
                "was later cut and joined. If the front looks seamless but the "
                "reverse shows many cut ends, assembly may have followed the "
                "embroidery rather than preceding it."
            ),
            figure(
                "miao-family-panel",
                (
                    "A full compositional field. The figures and butterfly forms "
                    "are built on a mirrored grid, with local colour changes "
                    "acting as accents."
                ),
            ),
            h2("On fibre and wear"),
            p(
                "Silk reflects light and holds colour intensely; cotton is more "
                "matte and tends to show abrasion more openly. On a sleeve panel "
                "worn for ceremony, the silk may remain bright under the arm "
                "while the cuff edge has lost its sheen. Those differences are "
                "part of the object’s history."
            ),
            h2("A note on names"),
            p(
                "“Sleeve panel” is an English convenience, not necessarily a "
                "local category. Garment construction varies, and a panel might "
                "be called a cuff band, an armband or a decorative strip. When "
                "documenting an object, record the local term if you can."
            ),
            h2("Related"),
        ],
        sources=["luo2012", "yang2008", "zhou2016"],
        related=[
            {
                "title": "Embroidered collar",
                "url": "/crafts/embroidery/objects/embroidered-collar/",
                "kicker": "Object",
            },
            {
                "title": "Split-thread work",
                "url": "/crafts/embroidery/techniques/split-thread/",
                "kicker": "Technique",
            },
            {
                "title": "Guizhou: Xijiang",
                "url": "/crafts/embroidery/regions/guizhou/",
                "kicker": "Region",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/motifs/butterfly-mother/",
        kind="Motif",
        eyebrow="Motif · Butterfly Mother",
        title="Butterfly Mother",
        seo_title="Butterfly Mother in Miao Embroidery: Context and Forms",
        description=(
            "The Butterfly Mother in Miao embroidery and oral tradition: how a "
            "creation figure appears in cloth, and why its forms resist a single "
            "symbolic reading."
        ),
        lede=(
            "In many Miao communities, the butterfly is more than an ornamental "
            "insect. It can be linked to creation narratives and to the idea of "
            "ancestry. In embroidery, however, the figure is rarely one fixed "
            "icon. It changes with region, technique and composition."
        ),
        image="miao-family-panel",
        image_caption=(
            "A “family portrait” composition from Xijiang. Butterfly-like forms "
            "are set beside human figures and animals, producing a field of "
            "relations rather than a single hero image."
        ),
        image_position="50% 45%",
        meta=[
            ("Updated", UPDATED),
            ("Motif family", "Animal · mythic ancestor"),
            ("Regional focus", "Guizhou · Hunan"),
            ("Evidence", "Luo 2012 · Zhou 2016 · Li 2023"),
        ],
        rail=[
            ("Chinese frame", "蝴蝶妈妈 (húdié māma)"),
            ("Appears in", "Garment panels, borders, sleeves, modern design"),
            ("Core caution", "Do not flatten all butterflies into one meaning"),
            ("Reading focus", "Relation between figure, symmetry and field"),
        ],
        blocks=[
            lead(
                "The first thing to notice is that Butterfly Mother is not always "
                "depicted as a literal butterfly. Sometimes the wings are clear; "
                "sometimes the body becomes a human or animal form; sometimes "
                "the reference is carried by a paired or repeating structure. "
                "The motif is a relationship, not a logo."
            ),
            h2("The narrative basis"),
            p(
                "Miao creation stories vary across communities. In the versions "
                "most often cited in Chinese scholarship, the butterfly is "
                "connected to the origin of human beings and to a larger set of "
                "mythic kin that can include the dragon, fish, bird and other "
                "creatures. Luo Xingmei’s study of Xijiang patterns places these "
                "figures within a visual field that is explicitly relational: "
                "humans, ancestors, animals and plants are shown together."
            ),
            p(
                "This is why the image above is useful. It is not a portrait of "
                "Butterfly Mother alone. It is a composition of repeated human "
                "figures and butterfly-like shapes in a mirrored grid. The mythic "
                "figure is part of a social field."
            ),
            h2("Visual forms"),
            bullets(
                [
                    "A symmetrical winged form, sometimes combined with a human face or body.",
                    "A small repeat unit used to fill a field rather than command its centre.",
                    "A paired motif, where the wings are doubled to create balance.",
                    "A simplified graphic form in modern design, often detached from the original garment context.",
                    "A cross-species figure in which butterfly, bird, fish or human features overlap.",
                ]
            ),
            callout(
                "A caution about translation",
                (
                    "“Butterfly Mother” is an English translation of a complex "
                    "set of names and stories. Do not assume that a butterfly "
                    "on a Bai or Han textile carries the same meaning. Even "
                    "within Miao communities, the figure’s form and narrative "
                    "differ."
                ),
                "caution",
            ),
            h2("Composition before symbol"),
            p(
                "A common mistake in design writing is to extract the butterfly "
                "and discard the field. In the Xijiang plates, the figure’s "
                "meaning is built through repetition, alignment and symmetry. "
                "The wings are not isolated; they face partners, touch human "
                "hands, or repeat across a grid."
            ),
            p(
                "If you are designing with the motif, decide what you are "
                "translating: the winged shape, the mirrored relation, the "
                "narrative figure or the social field. Those are different "
                "operations and should not be presented as the same thing."
            ),
            h2("Butterfly in other traditions"),
            p(
                "Butterflies also appear in Bai, Hui'an, Manchu and Han "
                "embroidery, often in flower-and-butterfly compositions associated "
                "with pairings, seasons or auspicious wishes. The visual overlap "
                "is real; the meanings are not automatically identical. Compare "
                "the local context before making a claim."
            ),
            figure(
                "bai-butterfly-spray",
                (
                    "A Bai peony-and-butterfly panel from Heqing. Compare the "
                    "vertical, garden-like composition with the mirrored, "
                    "grid-like Xijiang field."
                ),
            ),
            h2("How to look at it in cloth"),
            keypoints(
                "Four questions",
                [
                    "<strong>Is it singular or repeated?</strong> A central figure and a field unit play different roles.",
                    "<strong>What is it paired with?</strong> Flowers, humans, dragons and birds change the reading.",
                    "<strong>Which technique made it?</strong> A fine silk fill and a raised goldwork line produce very different creatures.",
                    "<strong>Who wore it?</strong> Everyday dress, festival dress and commercial products are not interchangeable.",
                ],
            ),
            h2("Related"),
        ],
        sources=["luo2012", "zhou2016", "li2023", "su2024"],
        related=[
            {
                "title": "Butterfly Mother and the Miao Dragon",
                "url": "/collections/butterfly-and-dragon/",
                "kicker": "Collection",
            },
            {
                "title": "Miao art and craft",
                "url": "/ethnic-groups/miao/",
                "kicker": "Ethnic group",
            },
            {
                "title": "The Phoenix motif",
                "url": "/crafts/embroidery/motifs/phoenix/",
                "kicker": "Motif",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/motifs/phoenix/",
        kind="Motif",
        eyebrow="Motif · Phoenix",
        title="The phoenix motif",
        seo_title="The Phoenix in Chinese Ethnic Embroidery",
        description=(
            "The phoenix in Chinese embroidery: how a pan-Chinese auspicious "
            "bird changes form across goldwork, floral and minority traditions."
        ),
        lede=(
            "The phoenix is one of the most portable figures in Chinese art. It "
            "can signify harmony, rank or blessing; it can fly through a courtly "
            "silk, a festival apron or a modern brand. In embroidery, its meaning "
            "is inseparable from the technique that made it."
        ),
        image="chaozhou-gold-phoenix",
        image_caption=(
            "Couched gold phoenix, Chaozhou. The bird is built from metallic "
            "thread over a drawn and padded structure, so its body behaves more "
            "like relief than like line."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Motif family", "Bird · auspicious creature"),
            ("Key traditions", "Chaozhou goldwork · Miao · Hui'an"),
            ("Evidence", "Shi 2017 · Luo 2012 · Zhang 2019"),
        ],
        rail=[
            ("Chinese", "凤凰 (fènghuáng)"),
            ("Common contexts", "Wedding, festival, ritual, rank"),
            ("Reading focus", "Tail rhythm, paired forms, metallic relief"),
            ("Caution", "Meaning changes with context"),
        ],
        blocks=[
            lead(
                "A phoenix in goldwork is not a phoenix in a fine silk fill. "
                "The first is built from a raised, reflective metal line; the "
                "second from changes of colour and direction. The same creature "
                "becomes a different kind of image."
            ),
            h2("A bird with many roles"),
            p(
                "The fenghuang is often described in English as the Chinese "
                "phoenix, although it is not the same creature as the Western "
                "phoenix. It appears in imperial, religious, wedding and "
                "decorative contexts. By the late imperial period it had become "
                "strongly associated with female rank and with harmonious "
                "pairing, but those associations do not exhaust its uses."
            ),
            p(
                "In ethnic embroidery, the bird is absorbed into local visual "
                "systems. It may appear paired with a dragon, framed by peonies, "
                "or reduced to a curling tail rhythm. It can be ceremonial and "
                "auspicious without being “imperial.”"
            ),
            h2("Chaozhou: the bird as relief"),
            p(
                "Shi Xiaofeng’s study of Chaozhou patterns describes padding "
                "and metallic couching as central to the region’s distinctive "
                "relief. The phoenix plate above makes the method visible: the "
                "gold thread is laid over a raised structure and secured with a "
                "finer thread. The eye reads the bird through shadow as much as "
                "through colour."
            ),
            p(
                "This is a useful test for a viewer. Turn the piece slightly. "
                "If the form changes dramatically as the light moves, you are "
                "looking at a three-dimensional embroidery strategy, not a "
                "printed or flat-filled image."
            ),
            h2("Miao and Hui'an: the bird in a field"),
            p(
                "In Miao embroidery, birds can appear as pairs within dense "
                "floral or mythic fields. In Hui'an work, bird-and-flower motifs "
                "often sit within narrow borders or small appliqué patches. The "
                "scale is different, but the principle is similar: the bird is "
                "rarely alone."
            ),
            figure(
                "huian-pale-set",
                (
                    "Butterfly and flower patches from Hui'an. Birds enter the "
                    "same small-scale floral repertoire; the border is often "
                    "the frame that makes the motif legible."
                ),
            ),
            h2("Reading a phoenix"),
            keypoints(
                "Four visual clues",
                [
                    "<strong>Tail:</strong> the long, curling tail is the motif’s main rhythm; it can be geometric, feathery or drawn in metallic thread.",
                    "<strong>Pairing:</strong> a phoenix with a dragon often stages a complementary relationship; the pairing is not automatically romantic in every context.",
                    "<strong>Ground:</strong> red and gold signal celebration in many contexts, but a pale silk ground can turn the same bird into a quieter, courtly image.",
                    "<strong>Technique:</strong> padding, couching and silk shading change the bird’s volume and reflectivity.",
                ],
            ),
            callout(
                "Do not flatten the bird into a brand",
                (
                    "A phoenix is not a ready-made logo for “Chinese culture.” "
                    "If you adapt it, state which visual tradition you are "
                    "drawing from and what you have changed. The difference "
                    "between homage and extraction is usually documentation."
                ),
                "caution",
            ),
            h2("Related"),
        ],
        sources=["shi2017", "luo2012", "zhang2019", "su2024"],
        related=[
            {
                "title": "Chaozhou raised gold",
                "url": "/crafts/embroidery/regions/guangdong/",
                "kicker": "Region",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
            {
                "title": "Embroidery",
                "url": "/crafts/embroidery/",
                "kicker": "Craft dossier",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/",
        kind="Craft dossier",
        eyebrow="Craft · 刺绣",
        title="Embroidery",
        seo_title=(
            "Chinese Ethnic Embroidery: Techniques, Motifs and Six Living "
            "Traditions"
        ),
        description=(
            "An English field guide to Chinese ethnic embroidery: split-thread, "
            "satin stitch, appliqué and shading; Miao, Hui'an, Chaozhou, Qiang "
            "and Bai traditions."
        ),
        lede=(
            "A stitch is a small decision repeated until it becomes a surface. "
            "This dossier follows that surface through six textile traditions "
            "and asks what each one can tell us about place, work and meaning."
        ),
        image="miao-red-dragon",
        image_caption=(
            "Miao embroidery panel called “Festival” from Xijiang, Guizhou. "
            "The central rider sits on a dragon-like creature; paired birds, "
            "bats and flowers fill the surrounding field."
        ),
        image_position="50% 43%",
        meta=[
            ("Updated", UPDATED),
            ("Reading time", "15 min"),
            ("Regional dossiers", "6"),
            ("Technique dossiers", "4"),
        ],
        rail=[
            ("Also called", "Needlework, 刺绣 (cìxiù)"),
            ("Common grounds", "Silk, cotton, hemp, indigo-dyed cloth"),
            ("Stitches discussed", "Split-thread, satin, appliqué, padding, goldwork, shading"),
            ("Geographic focus", "Guizhou, Hunan, Fujian, Guangdong, Sichuan, Yunnan"),
        ],
        blocks=[
            lead(
                "Chinese embroidery is not a single style with regional "
                "variations. It is a family of material systems. The same "
                "flower, dragon or butterfly can be worked into a flat silk "
                "plane, a raised gold relief or a densely mirrored grid, and "
                "the change in technique changes what the motif can mean."
            ),
            h2("What counts as embroidery here"),
            p(
                "In this guide, embroidery means thread worked through or onto "
                "an existing cloth. That excludes pattern built during weaving, "
                "such as brocade or kesi, and resist-dyed surfaces such as batik "
                "and tie-dye. The boundary matters because “patterned textile” "
                "is not a synonym for “embroidery.”"
            ),
            p(
                "The traditions below include Han and non-Han communities. We "
                "do not use “ethnic embroidery” to mean a single visual grammar. "
                "The phrase is useful only when it points to specific social and "
                "regional histories."
            ),
            quote(
                (
                    "Luo Xingmei describes embroidery in Xijiang as something "
                    "that can function as a record in the absence of a written "
                    "text. The point is not that every motif is a sentence, but "
                    "that composition, repetition and placement carry memory."
                ),
                "Paraphrase of Luo Xingmei (2012)",
            ),
            h2("A stitch is a decision"),
            p(
                "Technique is not a neutral vehicle for a motif. Padding raises "
                "a dragon above the ground; splitting a thread allows a petal to "
                "turn almost imperceptibly from red to white; a paper template "
                "fixes a shape before the first stitch; a satin surface changes "
                "colour as the direction of the thread shifts."
            ),
            p(
                "Start with four moves. They are not a complete taxonomy, but "
                "they train the eye to see how an embroidered surface was built."
            ),
            link_cards(
                [
                    {
                        "kicker": "Technique",
                        "title": card["title"],
                        "description": card["description"],
                        "url": card["url"],
                        "mark": card["mark"],
                        "label_cn": card["cn"],
                    }
                    for card in TECHNIQUE_CARDS
                ]
            ),
            h2("Six traditions, six grammars"),
            p(
                "The six entries below are a starting comparative set, not a "
                "ranking or a canon. Each is anchored in a field study supplied "
                "for this project. The images are research plates, not anonymous "
                "“ethnic patterns.”"
            ),
            link_cards(
                [
                    {
                        "kicker": item["kicker"],
                        "title": item["title"],
                        "description": item["description"],
                        "url": item["url"],
                        "image": item["image"],
                    }
                    for item in TRADITIONS
                ]
            ),
            h2("Objects are arguments about use"),
            p(
                "A collar, a sleeve panel and a waistcoat are not canvases. Each "
                "has an edge, a seam, a direction of wear and a social occasion. "
                "Those constraints decide where the embroidery can sit and how "
                "large a motif can grow."
            ),
            link_cards(
                [
                    {
                        "kicker": item["kicker"],
                        "title": item["title"],
                        "description": item["description"],
                        "url": item["url"],
                        "image": item["image"],
                    }
                    for item in OBJECTS
                ]
            ),
            h2("Motifs do not travel alone"),
            p(
                "A butterfly or dragon is rarely isolated. It is part of a "
                "composition: paired with a flower, repeated across a field, "
                "framed by a border, or set in relation to a human figure. "
                "Meaning belongs to the arrangement as much as to the creature."
            ),
            callout(
                "On reading meaning",
                (
                    "Many English craft sites turn regional motifs into a "
                    "universal symbol dictionary. We do not. A butterfly can "
                    "carry creation-story associations in Miao oral tradition and "
                    "a very different set of auspicious meanings elsewhere. "
                    "Always ask: made by whom, worn by whom, for what occasion?"
                ),
                "caution",
            ),
            link_cards(
                [
                    {
                        "kicker": item["kicker"],
                        "title": item["title"],
                        "description": item["description"],
                        "url": item["url"],
                        "image": item["image"],
                    }
                    for item in MOTIFS
                ]
            ),
            h2("How to read an embroidered surface"),
            keypoints(
                "A five-minute examination",
                [
                    "<strong>Look at the ground.</strong> Silk, cotton, hemp and indigo cloth accept thread differently.",
                    "<strong>Follow the direction.</strong> Stitches usually follow a form, a garment seam or a grid. Random direction is a clue, not a conclusion.",
                    "<strong>Turn it over.</strong> The reverse shows knots, carried threads and whether the design was built from one continuous sequence.",
                    "<strong>Find the repeat.</strong> Ask whether the pattern was drawn, counted, stitched from a paper template or built freehand.",
                    "<strong>Look at wear.</strong> Hems, cuffs and folds reveal how the object actually lived.",
                ],
            ),
            h2("What this guide does not claim"),
            p(
                "We do not claim that six traditions represent all embroidery "
                "in China. We do not give prices without a current market check. "
                "And we do not attribute a meaning to a motif unless the source "
                "or the maker supports it."
            ),
            p(
                "What we can do is show how a small number of well-documented "
                "objects work, and give you the vocabulary to ask better "
                "questions of the next object you see."
            ),
            h2("Where to begin"),
            p(
                "If you are new to the subject, start with the hand-versus-machine "
                "guide. If you are designing, start with the four technique "
                "studies. If you are travelling, begin with the regional "
                "dossiers and treat them as research notes, not shopping maps."
            ),
            link_cards(
                [
                    {
                        "kicker": "Guide",
                        "title": "Hand or machine? Reading embroidery",
                        "description": "A practical visual checklist.",
                        "url": "/guides/authenticity/embroidery/",
                    },
                    {
                        "kicker": "Collection",
                        "title": "One Thread, Four Moves",
                        "description": "A visual comparison of four stitch strategies.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Buying ethnic embroidery",
                        "description": "What to ask before money changes hands.",
                        "url": "/guides/buying/embroidery/",
                    },
                ]
            ),
        ],
        sources=[
            "luo2012",
            "zhang2019",
            "shi2017",
            "zhangqiao2018",
            "su2024",
            "zhou2016",
            "yang2008",
            "li2023",
        ],
        related=[
            {
                "title": "Textiles and dyeing",
                "url": "/crafts/textiles/",
                "kicker": "Craft family",
            },
            {
                "title": "Split-thread work",
                "url": "/crafts/embroidery/techniques/split-thread/",
                "kicker": "Technique",
            },
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/techniques/split-thread/",
        kind="Technique",
        eyebrow="Technique · 破线绣",
        title="Split-thread work",
        seo_title="Split-Thread Embroidery: How Silk Floss Becomes a Surface",
        description=(
            "How split-thread embroidery works: silk floss, paper patterns, "
            "stitch direction and the surface effects that distinguish it."
        ),
        lede=(
            "A silk thread can be opened into finer filaments. Split-thread "
            "embroidery uses that act of division to build a smoother, flatter "
            "surface than a standard floss could produce."
        ),
        image="miao-flower-panel",
        image_caption=(
            "A floral medallion on dark cloth. The apparent fineness of the "
            "petals comes from thread preparation as much as from the drawing."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Time to learn", "Months to years"),
            ("Evidence", "Luo 2012 · Yang 2008"),
        ],
        rail=[
            ("Chinese", "破线绣 (pòxiàn xiù)"),
            ("Core action", "Splitting and smoothing silk floss"),
            ("Typical ground", "Dark silk or cotton"),
            ("Reading clue", "Very fine, directional coverage"),
        ],
        blocks=[
            lead(
                "Split-thread work is less a single stitch than a preparation "
                "system. The maker divides a silk thread, controls its twist and "
                "then lays it in fine parallel or directional passes. The result "
                "is often described as painterly—but the effect is achieved by "
                "fibre control, not by brushwork."
            ),
            h2("What split-thread work is"),
            p(
                "Luo Xingmei lists split-thread embroidery among the stitch "
                "families used in Xijiang, distinguishing coarse and fine "
                "divisions of the thread. Yang Tao describes the technique as "
                "producing a smooth, layered surface with a decorative sheen. "
                "The shared emphasis is not the outline but the quality of the "
                "filled plane."
            ),
            p(
                "The technique often begins with a pattern fixed to the ground "
                "with paste or a paper template. The embroiderer then works over "
                "or around that guide. A useful rule: do not call a motif "
                "“split-thread” simply because it is small. The term should be "
                "reserved for work in which the thread itself is divided."
            ),
            h2("Materials"),
            bullets(
                [
                    "Mulberry silk floss, often with a high lustre; the maker may split a commercial skein into finer plies.",
                    "A smooth, closely woven ground: silk satin, silk twill or a fine cotton.",
                    "A paper or paste pattern when the design is built over a guide.",
                    "A fine needle and, depending on the maker, a wax or smoothing agent.",
                    "Good oblique light for judging the direction of the filaments.",
                ]
            ),
            h2("How it is worked"),
            steps(
                [
                    {
                        "title": "Prepare the design",
                        "text": (
                            "Fix the drawing to the ground. In many Miao practices "
                            "the shape is pasted or outlined first; the embroidery "
                            "is then built within it."
                        ),
                    },
                    {
                        "title": "Divide the floss",
                        "text": (
                            "Split the silk into the required number of filaments. "
                            "The finer the division, the longer the work and the "
                            "more subtle the surface."
                        ),
                    },
                    {
                        "title": "Establish direction",
                        "text": (
                            "Decide whether the stitches will follow the drawing, "
                            "the weave or a light direction. The same petal can "
                            "look flat or dimensional depending on this choice."
                        ),
                    },
                    {
                        "title": "Build the fill",
                        "text": (
                            "Lay the stitches closely, controlling tension so the "
                            "floss sits on the surface rather than sinking into "
                            "the ground."
                        ),
                    },
                    {
                        "title": "Finish the boundary",
                        "text": (
                            "Add outline, couched thread or a contrasting border. "
                            "The edge can either sharpen the form or deliberately "
                            "soften it."
                        ),
                    },
                ]
            ),
            callout(
                "Look for this",
                (
                    "Under raking light, a split-thread fill should show a "
                    "continuous directional sheen. A print or a coarse "
                    "machine fill may have a very even surface but lacks the "
                    "small changes in reflection created by individual silk "
                    "filaments."
                ),
                "note",
            ),
            h2("Why it reads as painting"),
            p(
                "A filled petal can move from dark red to pale pink without a "
                "visible change of material. This is achieved by changing the "
                "floss, the density of the fill and the direction of the "
                "stitches. The eye reads those changes as light falling across "
                "a curved surface."
            ),
            p(
                "The technique is especially effective on dark grounds, where a "
                "pale fill appears to lift off the cloth. That is one reason the "
                "photographs in this project often show black or deep indigo "
                "surrounds: the contrast is part of the design, not a neutral "
                "photographic background."
            ),
            h2("Where it appears"),
            p(
                "This dossier treats split-thread work as a technique found in "
                "parts of Guizhou, including Miao communities around Xijiang. "
                "That is not the same as saying it belongs to one ethnic group "
                "everywhere. Technique travels with marriage, markets and "
                "teaching, and local names vary."
            ),
            figure(
                "miao-family-panel",
                (
                    "A larger composition from Xijiang. When a fine fill is set "
                    "inside a dense border, the eye is asked to move between two "
                    "different scales at once."
                ),
            ),
            h2("What can go wrong"),
            bullets(
                [
                    "Floss that is split too aggressively can lose cohesion and pill.",
                    "Uneven tension creates a surface that looks dull from one direction and shiny from another.",
                    "A pasted pattern that is not removed cleanly can stiffen the cloth or leave a visible ridge.",
                    "A dense fill on a weak ground can pull the weave out of alignment.",
                    "Daylight can hide flattening; inspect with oblique light and from a distance.",
                ]
            ),
            h2("See it in context"),
            p(
                "Split-thread work is best understood beside satin filling and "
                "gradient shading. All three aim at a controlled surface, but "
                "they change the viewer’s perception in different ways: one "
                "through filament, one through direction, one through colour."
            ),
            link_cards(
                [
                    {
                        "kicker": "Next technique",
                        "title": "Satin-stitch filling",
                        "description": "Direction, tension and the behaviour of light.",
                        "url": "/crafts/embroidery/techniques/satin-stitch/",
                    },
                    {
                        "kicker": "Related technique",
                        "title": "Gradient shading",
                        "description": "A staged colour transition rather than a single stitch.",
                        "url": "/crafts/embroidery/techniques/shading/",
                    },
                    {
                        "kicker": "Regional dossier",
                        "title": "Xijiang and Qiandongnan",
                        "description": "The material context for the plates in this study.",
                        "url": "/crafts/embroidery/regions/guizhou/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "yang2008", "li2023"],
        related=[
            {
                "title": "Embroidery",
                "url": "/crafts/embroidery/",
                "kicker": "Craft dossier",
            },
            {
                "title": "Satin-stitch filling",
                "url": "/crafts/embroidery/techniques/satin-stitch/",
                "kicker": "Technique",
            },
            {
                "title": "A family portrait in thread",
                "url": "/ethnic-groups/miao/",
                "kicker": "Ethnic group",
            },
        ],
        schema_type="HowTo",
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/techniques/satin-stitch/",
        kind="Technique",
        eyebrow="Technique · 平绣",
        title="Satin-stitch filling",
        seo_title="Satin-Stitch Filling in Chinese Embroidery: A Practical Guide",
        description=(
            "A close guide to satin-stitch filling in Chinese ethnic embroidery: "
            "ground preparation, stitch direction, coverage and what to look for."
        ),
        lede=(
            "Satin stitch is often treated as the simplest embroidery stitch. In "
            "practice, it is a precision exercise: every pass must share the "
            "same tension and direction, or the surface breaks into bands of "
            "light."
        ),
        image="huian-pale-set",
        image_caption=(
            "Appliqué and satin-stitch patches from Hui'an, Fujian. The smooth "
            "fill is only one layer of a more structural edge treatment."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Time to learn", "Weeks to months"),
            ("Evidence", "Luo 2012 · Zhang 2019"),
        ],
        rail=[
            ("Chinese", "平绣 (píngxiù)"),
            ("Core action", "Parallel filling stitches"),
            ("Variants", "Vertical, horizontal and diagonal"),
            ("Reading clue", "Unified direction and controlled sheen"),
        ],
        blocks=[
            lead(
                "A satin-stitch plane is made from adjacent stitches that fill a "
                "shape. The needle does not draw a line; it builds a surface. "
                "The skill lies in keeping that surface coherent at the scale of "
                "the whole motif."
            ),
            h2("What the term covers"),
            p(
                "In the Chinese sources used here, 平绣 is a family of flat "
                "filling stitches rather than a single rigid pattern. Zhang "
                "Yunfan describes straight, horizontal and diagonal variants in "
                "Hui'an work. Luo Xingmei places the technique among the common "
                "stitch families of Xijiang. The underlying principle is "
                "consistent: closely spaced stitches cover the ground while "
                "remaining individually legible under raking light."
            ),
            h2("Materials and setup"),
            bullets(
                [
                    "A smoothly woven ground; a rough surface will break the reflection of the stitches.",
                    "A hoop or frame that keeps the cloth at an even tension without stretching it out of shape.",
                    "A needle appropriate to the ground: too large a needle opens holes the next stitch cannot close.",
                    "A design guide, whether drawn directly, transferred or cut from paper.",
                    "Patience at the edges, where the direction must be resolved without crowding.",
                ]
            ),
            h2("How it is worked"),
            steps(
                [
                    {
                        "title": "Orient the shape",
                        "text": (
                            "Decide which direction the light should travel "
                            "across the motif. A leaf, a petal and a flat "
                            "geometric field each suggest a different answer."
                        ),
                    },
                    {
                        "title": "Set the edge",
                        "text": (
                            "Establish the outline or the first row. It becomes "
                            "the reference for every following stitch."
                        ),
                    },
                    {
                        "title": "Fill consistently",
                        "text": (
                            "Keep the needle angle and the distance between "
                            "stitches constant. Do not pull each stitch tighter "
                            "than the one before it."
                        ),
                    },
                    {
                        "title": "Resolve the final edge",
                        "text": (
                            "The last fill row is the hardest. A crisp edge may "
                            "need outline stitching, couching or a second layer "
                            "of fill."
                        ),
                    },
                ]
            ),
            callout(
                "A front-and-back test",
                (
                    "Do not evaluate a satin fill only from the front. Turn the "
                    "piece over. Carried threads, knots and compressed ground "
                    "are part of the object’s structure—and are useful evidence "
                    "when you are trying to understand how it was made."
                ),
                "note",
            ),
            h2("What changes the look"),
            table(
                ["Variable", "Effect"],
                [
                    [
                        "Direction",
                        "A single direction creates a flat plane; changing direction between motifs makes each form catch light separately.",
                    ],
                    [
                        "Density",
                        "Too open a spacing reveals the ground; too tight a spacing crowds the cloth and produces a hard ridge.",
                    ],
                    [
                        "Ground colour",
                        "A dark ground makes pale silk look brighter; a white ground can flatten a pale fill.",
                    ],
                    [
                        "Thread twist",
                        "A tightly twisted thread reflects more sharply; a loosely twisted thread gives a softer, less graphic surface.",
                    ],
                ],
                "Satin stitch is a system of variables, not a fixed texture.",
            ),
            h2("Where to see it"),
            p(
                "The technique appears across many Chinese traditions. This "
                "project focuses on its use in Miao garment panels and Hui'an "
                "dress patches, where the fill often sits beside appliqué, "
                "couching and count-work. That combination is important: a "
                "surface described as “embroidered” is often built from several "
                "techniques."
            ),
            h2("What this page is not"),
            p(
                "This is not a stitch-by-stitch pattern for a specific garment. "
                "Regional practices differ in needle angle, edge treatment and "
                "ground preparation. Use the page to build visual vocabulary; "
                "learn the actual sequence from a maker, a workshop or a "
                "documented example."
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Technique",
                        "title": "Paper-mould appliqué",
                        "description": "When a cut shape, not a drawn line, organises the surface.",
                        "url": "/crafts/embroidery/techniques/paper-mold/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Hand or machine?",
                        "description": "Use the reverse, the repeats and the edges—not the price—to read a piece.",
                        "url": "/guides/authenticity/embroidery/",
                    },
                    {
                        "kicker": "Region",
                        "title": "Hui'an dress and coastal workwear",
                        "description": "Silhouette, labour and border composition in Fujian.",
                        "url": "/crafts/embroidery/regions/fujian/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "zhang2019", "yang2008"],
        related=[
            {
                "title": "Split-thread work",
                "url": "/crafts/embroidery/techniques/split-thread/",
                "kicker": "Technique",
            },
            {
                "title": "Gradient shading",
                "url": "/crafts/embroidery/techniques/shading/",
                "kicker": "Technique",
            },
            {
                "title": "Embroidery",
                "url": "/crafts/embroidery/",
                "kicker": "Craft dossier",
            },
        ],
        schema_type="HowTo",
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/techniques/paper-mold/",
        kind="Technique",
        eyebrow="Technique · 贴花 / 贴布",
        title="Paper-mould appliqué",
        seo_title="Paper-Mould Appliqué in Chinese Ethnic Embroidery",
        description=(
            "How paper templates and cut shapes organise Chinese ethnic "
            "embroidery, from Miao pattern preparation to Hui'an appliqué edges."
        ),
        lede=(
            "Before a shape can be stitched, it has to exist. Paper-mould "
            "appliqué is the moment when a drawing becomes a physical template—"
            "and sometimes a visible layer of the finished object."
        ),
        image="huian-pale-set",
        image_caption=(
            "Two appliqué-and-stitch patches from Hui'an. Cut silk creates a "
            "shape; stitching turns that shape into a secure surface."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Time to learn", "Days to months"),
            ("Evidence", "Luo 2012 · Yang 2008 · Zhang 2019"),
        ],
        rail=[
            ("Working terms", "贴花绣 (tiēhuā xiù), 贴布绣 (tiēbù xiù)"),
            ("Core action", "Cut, place and stitch a shape"),
            ("Common materials", "Paper, silk, cotton, paste"),
            ("Reading clue", "A clean raised edge and a visible layering logic"),
        ],
        blocks=[
            lead(
                "Appliqué is often described as “adding decoration.” That misses "
                "its structural role. A cut shape can reinforce an edge, create "
                "a clean field for further stitching, or make a motif legible "
                "from a distance. Paper and cloth patterns are tools, and "
                "sometimes the finished work retains evidence of both."
            ),
            h2("From pattern to layer"),
            p(
                "Luo Xingmei notes that Xijiang embroiderers often paste the "
                "intended pattern onto the cloth before stitching it. Yang Tao "
                "describes cut cloth shapes pinned and stitched into place. The "
                "two actions belong to a continuum: the maker first creates a "
                "shape, then decides whether it remains a hidden guide or becomes "
                "a visible layer."
            ),
            p(
                "This is why “paper-mould appliqué” and “appliqué” are not "
                "interchangeable in every context. In one case the paper is "
                "internal structure; in another, a cloth patch is the design. "
                "Read the edge and the reverse to tell which logic is at work."
            ),
            h2("Materials"),
            bullets(
                [
                    "Thin paper for a temporary pattern; heavier paper or card where the shape must hold a crisp contour.",
                    "A paste or tacking thread that will not stain the ground.",
                    "A ground cloth with enough body to support the applied layer.",
                    "Silk or cotton patches for visible appliqué; their weave determines how the edge behaves.",
                    "A fine needle for turning and securing the edge without flattening the shape.",
                ]
            ),
            h2("How it is worked"),
            steps(
                [
                    {
                        "title": "Cut the guide",
                        "text": (
                            "Draw or trace the shape and cut it from paper or "
                            "cloth. The cut line is the future silhouette, so "
                            "accuracy matters more than speed."
                        ),
                    },
                    {
                        "title": "Place and fix",
                        "text": (
                            "Position the shape on the ground. Paste, tack or "
                            "pin it using a method that leaves no residue."
                        ),
                    },
                    {
                        "title": "Secure the edge",
                        "text": (
                            "Stitch over or around the boundary. The stitch "
                            "choice determines whether the edge looks sharp, "
                            "soft or deliberately corded."
                        ),
                    },
                    {
                        "title": "Add the interior",
                        "text": (
                            "Fill, outline or layer the interior. The applied "
                            "shape may become a ground for further embroidery "
                            "rather than the final surface."
                        ),
                    },
                    {
                        "title": "Check the reverse",
                        "text": (
                            "Remove temporary supports cleanly. The back should "
                            "tell you whether the piece was built to be seen "
                            "from both sides or only from the front."
                        ),
                    },
                ]
            ),
            callout(
                "Look for this",
                (
                    "A cut shape has a direction: it can be flat, padded, "
                    "turned under or left raw. Those choices are often more "
                    "revealing than the motif itself. Compare the edge of a "
                    "petal with the edge of a geometric band; they may come "
                    "from different logics."
                ),
                "note",
            ),
            h2("Where it appears"),
            p(
                "Hui'an dress uses appliqué as part of a larger edge system: "
                "narrow borders, pale silk patches and dense embroidery sit at "
                "the garment’s openings and seams. Miao practice uses cut "
                "patterns and cloth shapes inside a denser, often darker field. "
                "The comparison is useful precisely because the results look "
                "so different."
            ),
            figure(
                "huian-textile-stack",
                (
                    "A group of Hui'an borders. Repeated cutting and edge "
                    "finishing produces a family of variations, not identical "
                    "copies."
                ),
            ),
            h2("What can go wrong"),
            bullets(
                [
                    "Thick paste can stiffen the ground and leave a visible tide line.",
                    "A shape pinned only at its centre may shift during edge stitching.",
                    "Cut edges that are not secured can fray into the fill.",
                    "A paper template left in place may become brittle or discolour with age.",
                ]
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Technique",
                        "title": "Satin-stitch filling",
                        "description": "The fill that often follows the cut shape.",
                        "url": "/crafts/embroidery/techniques/satin-stitch/",
                    },
                    {
                        "kicker": "Object",
                        "title": "Embroidered collar",
                        "description": "How an edge becomes a composition.",
                        "url": "/crafts/embroidery/objects/embroidered-collar/",
                    },
                    {
                        "kicker": "Region",
                        "title": "Hui'an dress and coastal workwear",
                        "description": "The context for the pale appliqué patches.",
                        "url": "/crafts/embroidery/regions/fujian/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "yang2008", "zhang2019"],
        related=[
            {
                "title": "Hui'an dress",
                "url": "/crafts/embroidery/regions/fujian/",
                "kicker": "Region",
            },
            {
                "title": "Embroidered collar",
                "url": "/crafts/embroidery/objects/embroidered-collar/",
                "kicker": "Object",
            },
            {
                "title": "One Thread, Four Moves",
                "url": "/collections/four-embroidery-methods/",
                "kicker": "Collection",
            },
        ],
        schema_type="HowTo",
    )
)


ARTICLES.append(
    page(
        path="/crafts/embroidery/techniques/shading/",
        kind="Technique",
        eyebrow="Technique · 晕色",
        title="Gradient shading",
        seo_title="Gradient Shading in Heqing Bai Embroidery",
        description=(
            "How Heqing Bai embroiderers use graded floss colour to make petals, "
            "leaves and butterflies turn from shadow into light."
        ),
        lede=(
            "Gradient shading is not a single stitch. It is a strategy for "
            "arranging colour so that a flat embroidered form appears to turn "
            "toward light."
        ),
        image="bai-blue-peonies",
        image_caption=(
            "Peonies and clouds on blue satin, Heqing, Yunnan. The petal changes "
            "from deep red through pink to white without a hard boundary."
        ),
        meta=[
            ("Updated", UPDATED),
            ("Time to learn", "Months"),
            ("Evidence", "Su 2024"),
        ],
        rail=[
            ("Chinese frame", "晕色 (yùnsè)"),
            ("Core action", "Sequencing floss colours"),
            ("Typical motifs", "Peony, butterfly, bird, fruit"),
            ("Reading clue", "A smooth but deliberate colour ladder"),
        ],
        blocks=[
            lead(
                "The effect looks easy: one colour seems to dissolve into the "
                "next. The method is more disciplined. The maker chooses a "
                "sequence of floss colours, controls the length and direction of "
                "each band, and decides exactly where the light should break."
            ),
            h2("What gradient shading does"),
            p(
                "Su Hongyan’s study of Heqing Bai embroidery describes a "
                "characteristic use of graded colour: red moving toward orange "
                "red, rose and pink, then into white; green shifting through "
                "grass green and pale green. The point is not the number of "
                "colours. It is the order in which the eye is asked to read them."
            ),
            p(
                "This is important when looking at floral embroidery. A flower "
                "is not shaded because it has many pinks. It is shaded because "
                "those pinks are arranged as a sequence that follows a petal’s "
                "form. Remove the sequence and the surface becomes busy without "
                "becoming dimensional."
            ),
            h2("Materials"),
            bullets(
                [
                    "A family of closely related floss colours, selected before stitching begins.",
                    "A ground that will not shift tone beneath the silk—usually a clear, saturated cloth.",
                    "A design that separates petal, leaf and edge clearly enough to accept several colour bands.",
                    "Good daylight or neutral artificial light; warm light can collapse subtle differences.",
                    "A notebook or sample board for testing the sequence before committing it.",
                ]
            ),
            h2("How it is worked"),
            steps(
                [
                    {
                        "title": "Choose the light path",
                        "text": (
                            "Decide where the light enters the motif and where "
                            "it falls away. The sequence follows that path, not "
                            "a generic inside-out rule."
                        ),
                    },
                    {
                        "title": "Build a colour ladder",
                        "text": (
                            "Select a small number of floss colours and order "
                            "them. Too few steps create obvious bands; too many "
                            "can turn into mud."
                        ),
                    },
                    {
                        "title": "Stitch in bands",
                        "text": (
                            "Work each band with a consistent direction. The "
                            "boundary between two bands should be planned, not "
                            "corrected later."
                        ),
                    },
                    {
                        "title": "Blend the transitions",
                        "text": (
                            "Use shorter stitches, a finer floss or an "
                            "intermediate colour to soften a hard join. This is "
                            "the step that makes the gradient read as light."
                        ),
                    },
                    {
                        "title": "Step back",
                        "text": (
                            "At arm’s length the sequence should disappear into "
                            "form. Up close, the individual bands should still "
                            "make sense as decisions."
                        ),
                    },
                ]
            ),
            callout(
                "Machine prints imitate the result, not the method",
                (
                    "A printed gradient can reproduce the colours of a shaded "
                    "petal, but it cannot reproduce the changing direction and "
                    "thickness of the threads. On the reverse, a printed shape "
                    "leaves no record of sequence. Use evidence from both sides."
                ),
                "note",
            ),
            h2("Why it matters to design"),
            p(
                "Modern design frequently flattens ethnic motifs into vector "
                "patterns. That can be a legitimate translation, but it removes "
                "the very thing this technique is built to do: show how a form "
                "responds to light. A designer using Heqing floral motifs should "
                "decide whether to preserve the shading logic, abstract it into a "
                "colour system, or deliberately set it aside."
            ),
            figure(
                "bai-butterfly-spray",
                (
                    "Peony and butterfly on a dark ground. The vertical "
                    "composition gives the eye a route through several colour "
                    "transitions."
                ),
            ),
            h2("What can go wrong"),
            bullets(
                [
                    "A pale ground can make the lightest band disappear.",
                    "Too many near-identical colours can read as a single muddy tone at a distance.",
                    "Uncontrolled stitch direction can make the gradient look patchy even when the colours are correct.",
                    "A hard seam between bands can break the illusion of a single curved surface.",
                ]
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Region",
                        "title": "Heqing Bai florals",
                        "description": "The workshop and pattern context behind this technique.",
                        "url": "/crafts/embroidery/regions/yunnan/",
                    },
                    {
                        "kicker": "Motif",
                        "title": "Butterfly Mother",
                        "description": "Butterflies in Miao narrative and pattern composition.",
                        "url": "/crafts/embroidery/motifs/butterfly-mother/",
                    },
                    {
                        "kicker": "Craft",
                        "title": "Embroidery",
                        "description": "Return to the main dossier.",
                        "url": "/crafts/embroidery/",
                    },
                ]
            ),
        ],
        sources=["su2024", "zhang2019"],
        related=[
            {
                "title": "Yunnan: Heqing Bai",
                "url": "/crafts/embroidery/regions/yunnan/",
                "kicker": "Regional dossier",
            },
            {
                "title": "Split-thread work",
                "url": "/crafts/embroidery/techniques/split-thread/",
                "kicker": "Technique",
            },
            {
                "title": "One Thread, Four Moves",
                "url": "/collections/four-embroidery-methods/",
                "kicker": "Collection",
            },
        ],
        schema_type="HowTo",
    )
)


ARTICLES.append(
    page(
        path="/collections/four-embroidery-methods/",
        kind="Collection",
        eyebrow="Collection · 一根线的四种走法",
        title="One Thread, Four Moves",
        seo_title="Four Chinese Embroidery Techniques Compared",
        description=(
            "Split-thread, satin stitch, paper-mould appliqué and gradient "
            "shading: four ways a needle changes the surface of cloth."
        ),
        lede=(
            "A thread can be opened, laid flat, cut into a shape or graded "
            "through colour. Four moves, four different ideas about what an "
            "embroidered surface should do."
        ),
        image="miao-flower-panel",
        image_caption=(
            "A floral medallion on a dark ground from Xijiang, Guizhou. "
            "The panel combines several stitch logics in one field."
        ),
        image_position="50% 45%",
        meta=[
            ("Updated", UPDATED),
            ("Format", "Visual essay"),
            ("Dossiers", "4 techniques"),
            ("Evidence", "Luo 2012 · Yang 2008 · Zhang 2019 · Su 2024"),
        ],
        rail=[
            ("Collection", "One Thread, Four Moves"),
            ("Craft", "Embroidery"),
            ("Regions", "Guizhou · Fujian · Yunnan"),
            ("Reading time", "8 min"),
        ],
        blocks=[
            lead(
                "Most introductions to embroidery list stitches. A stitch "
                "name, however, does not explain what the maker was trying to "
                "do. These four studies begin with the problem: how to make a "
                "thread become light, relief, shape or a controlled sequence "
                "of colour."
            ),
            h2("Why four moves"),
            p(
                "The four techniques in this collection are not a complete "
                "taxonomy of Chinese embroidery. They are four distinct "
                "answers to a common constraint: a flat ground, a flexible "
                "thread and a motif that must be made visible. Each answer "
                "leaves a different kind of evidence on the reverse."
            ),
            p(
                "Read them together. Split-thread work makes a surface look "
                "almost painted; satin stitch makes it catch light; appliqué "
                "builds a shape before the stitching begins; shading arranges "
                "colour as a sequence. The differences are easier to see when "
                "the techniques sit side by side."
            ),
            link_cards(
                [
                    {
                        "kicker": "01 · Technique",
                        "title": "Split-thread work",
                        "description": (
                            "Open a silk thread into finer filaments and the "
                            "needle can draw with a softer line."
                        ),
                        "url": "/crafts/embroidery/techniques/split-thread/",
                    },
                    {
                        "kicker": "02 · Technique",
                        "title": "Satin-stitch filling",
                        "description": (
                            "Parallel stitches build a plane whose colour "
                            "changes with direction and light."
                        ),
                        "url": "/crafts/embroidery/techniques/satin-stitch/",
                    },
                    {
                        "kicker": "03 · Technique",
                        "title": "Paper-mould appliqué",
                        "description": (
                            "Cut a shape first; stitch it into place second. "
                            "Structure and ornament arrive together."
                        ),
                        "url": "/crafts/embroidery/techniques/paper-mold/",
                    },
                    {
                        "kicker": "04 · Technique",
                        "title": "Gradient shading",
                        "description": (
                            "Arrange related floss colours so that a flat form "
                            "appears to turn toward light."
                        ),
                        "url": "/crafts/embroidery/techniques/shading/",
                    },
                ]
            ),
            h2("A comparison at a glance"),
            table(
                ["Technique", "Core action", "Visual result", "Look for"],
                [
                    [
                        "Split-thread",
                        "Divide silk into fine filaments",
                        "Soft, dense, almost painted",
                        "A smooth face; many fine passes on the reverse",
                    ],
                    [
                        "Satin stitch",
                        "Lay parallel stitches across a form",
                        "A light-catching plane with direction",
                        "Even tension; edges that follow the drawing",
                    ],
                    [
                        "Appliqué",
                        "Cut and secure a separate shape",
                        "A crisp silhouette or raised layer",
                        "A boundary between ground and applied cloth",
                    ],
                    [
                        "Shading",
                        "Sequence colours in bands",
                        "A form that seems to turn in light",
                        "A deliberate colour ladder, not a random blend",
                    ],
                ],
                "Four techniques, four kinds of evidence.",
            ),
            h2("What changes when the technique changes"),
            p(
                "A flower is a useful test. In split-thread work, the petal "
                "can be built from many fine passes, so the transition between "
                "colours is gradual and the surface stays soft. In satin "
                "stitch, the same petal becomes a set of long parallel planes; "
                "the flower now depends on the direction of the stitches. In "
                "appliqué, the petal may exist as a cut silk shape before a "
                "single decorative stitch is added. In shading, the petal is "
                "not a shape with colour applied to it; the colour sequence is "
                "the form."
            ),
            p(
                "This is why photographs can mislead. A printed textile can "
                "reproduce the colours of a shaded petal but not the order in "
                "which the threads were laid. A machine can imitate satin "
                "stitch at speed but may not reproduce the small changes of "
                "tension that make a hand-worked plane alive."
            ),
            figure(
                "bai-blue-peonies",
                (
                    "Peonies on blue satin, Heqing, Yunnan. The petal is read "
                    "through a controlled sequence of reds, pinks and white."
                ),
            ),
            h2("How to use this essay"),
            bullets(
                [
                    "Begin with the technique that matches what you can see: a glossy plane, a raised edge, a soft gradation or a cut silhouette.",
                    "Turn the object over. The reverse is often the clearest record of sequence and hand control.",
                    "Compare one detail across two traditions before comparing whole garments. Scale changes the meaning of a stitch.",
                    "Treat the technique pages as vocabulary, not as certificates of authenticity.",
                ]
            ),
            callout(
                "One object can contain several moves",
                (
                    "A single panel may combine appliqué, satin stitch, "
                    "couching and split-thread work. The useful question is not "
                    "“which technique is this?” but “which technique is doing "
                    "which job here?”"
                ),
                "note",
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Craft dossier",
                        "title": "Embroidery",
                        "description": "The wider field: six traditions, objects and motifs.",
                        "url": "/crafts/embroidery/",
                    },
                    {
                        "kicker": "Guide",
                        "title": "Hand or machine?",
                        "description": "How to read tension, repeat and the reverse.",
                        "url": "/guides/authenticity/embroidery/",
                    },
                    {
                        "kicker": "Motif study",
                        "title": "Butterfly Mother and the Miao Dragon",
                        "description": "Two mythic figures and the problem of a single meaning.",
                        "url": "/collections/butterfly-and-dragon/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "yang2008", "zhang2019", "su2024"],
        related=[
            {
                "title": "Split-thread work",
                "url": "/crafts/embroidery/techniques/split-thread/",
                "kicker": "Technique",
            },
            {
                "title": "Gradient shading",
                "url": "/crafts/embroidery/techniques/shading/",
                "kicker": "Technique",
            },
            {
                "title": "Embroidery",
                "url": "/crafts/embroidery/",
                "kicker": "Craft dossier",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/collections/butterfly-and-dragon/",
        kind="Collection",
        eyebrow="Collection · 蝴蝶妈妈与龙",
        title="Butterfly Mother and the Miao Dragon",
        seo_title="Butterfly Mother and the Miao Dragon: A Motif Study",
        description=(
            "Two figures in Miao embroidery, read through composition, "
            "regional variation and the limits of a universal symbol dictionary."
        ),
        lede=(
            "The butterfly and the dragon are often presented as fixed symbols. "
            "In the cloth, they are moving parts: paired, mirrored, scaled and "
            "recombined until meaning sits in the arrangement rather than the "
            "creature alone."
        ),
        image="miao-red-dragon",
        image_caption=(
            "“Festival” (庆节), a Miao embroidery panel from Xijiang, "
            "Qiandongnan, Guizhou. A rider sits on a dragon-like creature."
        ),
        image_position="50% 42%",
        meta=[
            ("Updated", UPDATED),
            ("Format", "Motif study"),
            ("Focus", "Miao embroidery, Guizhou and Hunan"),
            ("Evidence", "Luo 2012 · Zhou 2016 · Li 2023"),
        ],
        rail=[
            ("Figures", "Butterfly Mother · dragon"),
            ("Craft", "Embroidery"),
            ("Regions", "Qiandongnan · western Hunan"),
            ("Reading time", "7 min"),
        ],
        blocks=[
            lead(
                "A motif is not a word with a fixed definition. It is a form "
                "that acquires meaning through the company it keeps. In Miao "
                "embroidery, the butterfly and the dragon can appear as "
                "ancestral figures, as paired partners, as parts of a crowded "
                "field, or as small details inside a larger narrative. Reading "
                "them well means reading the whole composition."
            ),
            h2("Two figures, not one story"),
            p(
                "English-language craft writing often compresses Miao motifs "
                "into a short list: butterfly equals creation, dragon equals "
                "power, fish equals fertility. Such lists are easy to sell and "
                "hard to defend. The same figure can carry different "
                "associations across sub-groups, villages and generations."
            ),
            p(
                "Luo Xingmei’s study of Xijiang embroidery describes a dense "
                "pattern field in which human figures, animals, birds and "
                "flowers are repeated and mirrored. The point is not that each "
                "creature has a one-line meaning. It is that the field is built "
                "as a relationship: pairs face one another, borders answer "
                "centres, and small forms fill the spaces between larger ones."
            ),
            h2("The butterfly"),
            p(
                "In Miao oral tradition, the butterfly is associated with "
                "origins—sometimes as a mother figure, sometimes as one actor "
                "in a longer creation narrative. In embroidery, the motif is "
                "rarely a naturalistic butterfly. Wings may become a symmetrical "
                "frame for flowers, a pair of eyes, a mask-like face or a "
                "repeating unit in a border."
            ),
            p(
                "That formal flexibility is the point. The butterfly can be "
                "recognised without being illustrated literally. A maker can "
                "preserve the idea while changing the scale, the colour and the "
                "surrounding field. When a website reduces the motif to a "
                "single vector shape, it removes exactly this capacity for "
                "variation."
            ),
            figure(
                "miao-family-panel",
                (
                    "A “family portrait” composition: repeated human figures "
                    "and butterfly forms are built into a tightly mirrored grid."
                ),
            ),
            h2("The dragon"),
            p(
                "The dragon is equally mobile. In the Xijiang panel that opens "
                "this essay, a rider sits on a pink dragon-like creature. The "
                "dragon is not isolated as a heraldic animal; it is a support, "
                "a vehicle and a companion inside a busy field of birds, bats "
                "and flowers. In other compositions, the same creature may "
                "become a border, a mask or a partner to a phoenix."
            ),
            p(
                "Across Chinese textile traditions, dragon imagery is often "
                "read through rank and auspiciousness. In Miao embroidery, "
                "those associations may coexist with local narrative and "
                "ceremonial use. The safest reading is therefore layered: "
                "identify the figure, describe its role in the composition, and "
                "then ask what the object was made for."
            ),
            h2("A comparison, not a dictionary"),
            table(
                ["Question", "Butterfly", "Dragon"],
                [
                    [
                        "Common placement",
                        "Central medallion, mirrored field, border unit",
                        "Narrative panel, paired with a rider or phoenix",
                    ],
                    [
                        "Formal behaviour",
                        "Symmetry, repetition, wing-like framing",
                        "Curving body, stacked scales, mask-like face",
                    ],
                    [
                        "Risk of misreading",
                        "Assuming one fixed creation-story meaning",
                        "Borrowing a courtly meaning without checking use",
                    ],
                    [
                        "Better question",
                        "What is it paired with, and at what scale?",
                        "Who or what is riding, flanking or framing it?",
                    ],
                ],
                "Two motifs, two different reading problems.",
            ),
            callout(
                "Meaning is not a label",
                (
                    "A motif can be meaningful without having a single "
                    "translatable definition. Ask who made the object, who wore "
                    "it, on what occasion, and what else shares the field. "
                    "Those questions produce better readings than a universal "
                    "symbol list."
                ),
                "caution",
            ),
            h2("Reading a field"),
            bullets(
                [
                    "Start with the largest relationship: centre and border, pair and mirror, figure and ground.",
                    "Name what is certain before interpreting: rider, dragon, bird, flower, human figure.",
                    "Notice scale changes. A motif that is central in one panel may be a filler in another.",
                    "Compare two regions before generalising about “Miao” symbolism.",
                    "Treat oral tradition and workshop explanation as evidence with a source, not as a universal key.",
                ]
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Motif",
                        "title": "Butterfly Mother",
                        "description": "The figure, its variants and its limits as a symbol.",
                        "url": "/crafts/embroidery/motifs/butterfly-mother/",
                    },
                    {
                        "kicker": "Region",
                        "title": "Xijiang and Qiandongnan",
                        "description": "The pattern field that anchors this study.",
                        "url": "/crafts/embroidery/regions/guizhou/",
                    },
                    {
                        "kicker": "Collection",
                        "title": "One Thread, Four Moves",
                        "description": "How technique changes what a motif can do.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                ]
            ),
        ],
        sources=["luo2012", "zhou2016", "li2023"],
        related=[
            {
                "title": "Butterfly Mother",
                "url": "/crafts/embroidery/motifs/butterfly-mother/",
                "kicker": "Motif",
            },
            {
                "title": "The phoenix motif",
                "url": "/crafts/embroidery/motifs/phoenix/",
                "kicker": "Motif",
            },
            {
                "title": "Miao art and craft",
                "url": "/ethnic-groups/miao/",
                "kicker": "Ethnic group",
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/guides/authenticity/embroidery/",
        kind="Guide",
        eyebrow="Guide · 手工与机绣",
        title="Hand or machine? Reading embroidery",
        seo_title="Hand vs Machine Embroidery: How to Read the Evidence",
        description=(
            "A visual checklist for reading hand and machine embroidery: "
            "tension, repeats, edges, reverse and wear—without pretending to "
            "offer a certificate."
        ),
        lede=(
            "There is no single test that separates hand from machine work. "
            "There are patterns of evidence. Read several at once, and let the "
            "object tell you how it was made."
        ),
        image="huian-textile-stack",
        image_caption=(
            "A stack of narrow embroidered borders from Hui'an, Fujian. "
            "Edge treatment and repeat are often more revealing than the motif."
        ),
        image_position="50% 50%",
        meta=[
            ("Updated", UPDATED),
            ("Format", "Authenticity guide"),
            ("Time needed", "5–10 minutes with the object"),
            ("Evidence", "Zhang 2019 · Luo 2012 · Yang 2008"),
        ],
        rail=[
            ("What this is", "A visual reading guide"),
            ("What this is not", "An appraisal or certificate"),
            ("Best evidence", "Reverse, edges, tension, wear"),
            ("Works for", "Embroidery on garments and panels"),
        ],
        blocks=[
            lead(
                "The question “is it hand-made?” is often asked as a test of "
                "value. It is better asked as a question about process. Hand "
                "work can be rough; machine work can be excellent. What "
                "changes is the kind of evidence left in the cloth."
            ),
            h2("Start with the reverse"),
            p(
                "Turn the object over before you decide anything. The front is "
                "designed to be seen; the back records how the design was "
                "built. Look for carried threads, knots, starting and finishing "
                "points, and whether the same shape was worked in one sequence "
                "or assembled from several."
            ),
            figure(
                "huian-green-vest-back",
                (
                    "Back view of a Hui'an waistcoat. The reverse and the "
                    "finishing of the edges are part of the object's evidence."
                ),
            ),
            h2("Six things to look at"),
            steps(
                [
                    {
                        "title": "Tension",
                        "text": (
                            "Hand work often shows small changes in tension "
                            "across a field. Perfectly uniform tension is not "
                            "proof of machine work, but it is a clue worth "
                            "following."
                        ),
                    },
                    {
                        "title": "Direction",
                        "text": (
                            "Follow the stitch direction within a form. Hand "
                            "workers may change direction to model a curve; "
                            "machine programs often follow a fixed path."
                        ),
                    },
                    {
                        "title": "Repeat",
                        "text": (
                            "Compare repeated motifs. Hand repeats vary in "
                            "small ways; machine repeats tend to be identical. "
                            "Variation is not automatically hand work, and "
                            "identical repeats are not automatically machine "
                            "work."
                        ),
                    },
                    {
                        "title": "Edges",
                        "text": (
                            "Look at how a shape is terminated. A hand-worked "
                            "edge may be turned, overcast or finished with a "
                            "different stitch; a machine edge may be cut or "
                            "sealed in a way that leaves a synthetic line."
                        ),
                    },
                    {
                        "title": "Thread",
                        "text": (
                            "Observe the filament. Silk floss, cotton and "
                            "metallic threads behave differently. A very glossy, "
                            "perfectly round synthetic thread is a material "
                            "clue, not a verdict."
                        ),
                    },
                    {
                        "title": "Wear",
                        "text": (
                            "Wear accumulates where the body folds, rubs and "
                            "rests. A piece can be old and machine-made, or new "
                            "and hand-made; age and technique are separate "
                            "questions."
                        ),
                    },
                ]
            ),
            h2("What machine work does well"),
            p(
                "Machine embroidery is not a synonym for bad quality. It can "
                "produce precise repeats, durable borders and complex fills at "
                "a scale that hand work cannot match economically. Many "
                "contemporary garments combine machine and hand processes. The "
                "problem begins when machine work is described as hand work, or "
                "when “hand-made” is used to imply a provenance that the object "
                "does not have."
            ),
            h2("What photographs cannot tell you"),
            p(
                "A photograph can show a motif, a colour and a general surface. "
                "It usually cannot show tension across the whole object, the "
                "reverse, the smell of the cloth, the weight of the metal "
                "thread or the way an edge has been finished. Treat an online "
                "image as a first look, not a diagnosis."
            ),
            callout(
                "A caution about certainty",
                (
                    "This guide describes visual evidence. It does not date, "
                    "value or authenticate an object. For a purchase of "
                    "consequence, ask for detailed photographs of the reverse, "
                    "the edges and the materials, and consult someone who can "
                    "handle the piece."
                ),
                "caution",
            ),
            h2("A careful vocabulary"),
            table(
                ["Term", "Use it to mean", "Do not use it to mean"],
                [
                    [
                        "Hand-worked",
                        "Stitching controlled by a person",
                        "Automatically old, rare or valuable",
                    ],
                    [
                        "Machine-embroidered",
                        "Stitching produced by a machine",
                        "Automatically poor quality",
                    ],
                    [
                        "Traditional",
                        "A technique with a documented lineage",
                        "A guarantee of regional origin",
                    ],
                    [
                        "Ethnic style",
                        "A visual reference to a cultural tradition",
                        "A statement of community authorship",
                    ],
                ],
                "Words that are often asked to carry more weight than they can.",
            ),
            h2("If you are buying"),
            bullets(
                [
                    "Ask who made the piece and where the making happened. A name and a place are better than an adjective.",
                    "Ask for the reverse. A seller who cannot show it is asking you to guess.",
                    "Ask what the materials are. Silk, cotton, hemp, metallic thread and synthetic floss age differently.",
                    "Ask whether the piece is new, vintage or repaired. Repair is not a defect, but it should be disclosed.",
                    "Do not rely on a single label such as “Miao” or “hand-made.” Ask what the label is based on.",
                ]
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Guide",
                        "title": "Buying ethnic embroidery",
                        "description": "Questions to ask before money changes hands.",
                        "url": "/guides/buying/embroidery/",
                    },
                    {
                        "kicker": "Craft dossier",
                        "title": "Embroidery",
                        "description": "Techniques, regions and objects in context.",
                        "url": "/crafts/embroidery/",
                    },
                    {
                        "kicker": "Collection",
                        "title": "One Thread, Four Moves",
                        "description": "Four technique studies side by side.",
                        "url": "/collections/four-embroidery-methods/",
                    },
                ]
            ),
        ],
        sources=["zhang2019", "luo2012", "yang2008", "shi2017"],
        related=[
            {
                "title": "Buying ethnic embroidery",
                "url": "/guides/buying/embroidery/",
                "kicker": "Guide",
            },
            {
                "title": "Paper-mould appliqué",
                "url": "/crafts/embroidery/techniques/paper-mold/",
                "kicker": "Technique",
            },
            {
                "title": "Hui'an dress",
                "url": "/crafts/embroidery/regions/fujian/",
                "kicker": "Region",
            },
        ],
        faq=[
            {
                "q": "Can a hand-embroidered piece have perfectly even stitches?",
                "a": (
                    "Yes. Skilled makers can produce very even work. Evenness "
                    "alone is not evidence of machine work; look at the reverse, "
                    "the edges and the small changes in direction."
                ),
            },
            {
                "q": "Is machine embroidery always lower quality?",
                "a": (
                    "No. Machine work can be precise and durable. The important "
                    "question is whether the process is described honestly and "
                    "whether the materials suit the object."
                ),
            },
            {
                "q": "Can I authenticate a piece from photographs?",
                "a": (
                    "Photographs can support a first judgment but rarely settle "
                    "authenticity. You need the reverse, the edges, the "
                    "materials and, ideally, the object in hand."
                ),
            },
        ],
    )
)


ARTICLES.append(
    page(
        path="/guides/buying/embroidery/",
        kind="Guide",
        eyebrow="Guide · 购买与来源",
        title="Buying ethnic embroidery",
        seo_title="Buying Chinese Ethnic Embroidery: A Practical Guide",
        description=(
            "How to buy Chinese ethnic embroidery with care: provenance, "
            "materials, condition, repair and the questions that matter more "
            "than “ethnic” styling."
        ),
        lede=(
            "The most useful thing to buy is not a style. It is a made object "
            "with a traceable maker, place and material history. That is also "
            "the hardest thing to find online."
        ),
        image="chaozhou-festival-apron",
        image_caption=(
            "A ceremonial textile in red and gold, Chaozhou, Guangdong. "
            "Ceremonial pieces often carry more complex provenance than "
            "decorative panels."
        ),
        image_position="50% 45%",
        meta=[
            ("Updated", UPDATED),
            ("Format", "Buying guide"),
            ("Scope", "Garments, panels and borders"),
            ("Evidence", "Zhang 2019 · Shi 2017 · Su 2024"),
        ],
        rail=[
            ("Priority", "Provenance before pattern"),
            ("Ask for", "Reverse, edges, material, repair history"),
            ("Avoid", "Invented lineages and “master” claims"),
            ("Remember", "Price is not a certificate"),
        ],
        blocks=[
            lead(
                "A beautiful motif is easy to photograph. Provenance is not. "
                "The following questions are designed to slow a purchase down "
                "long enough for the important facts to appear: who made the "
                "piece, where, with what materials, and what has happened to it "
                "since."
            ),
            h2("Provenance before pattern"),
            p(
                "“Ethnic embroidery” is a styling phrase, not a place of "
                "origin. Two objects can share a butterfly motif and come from "
                "different regions, makers and markets. Ask for the specific "
                "tradition, the community and the workshop. If the seller "
                "cannot name them, treat the attribution as a description of "
                "appearance rather than a claim about authorship."
            ),
            p(
                "Provenance does not always mean a formal certificate. It can "
                "be a maker's name, a village, a family workshop, a dated "
                "purchase, an old photograph or a repair record. What matters "
                "is that the story can be checked and that the seller is "
                "willing to be specific."
            ),
            h2("Ten questions to ask"),
            steps(
                [
                    {
                        "title": "Who made it?",
                        "text": "Ask for a person or workshop, not a region alone.",
                    },
                    {
                        "title": "Where was it made?",
                        "text": "A village, town or city is more useful than a province.",
                    },
                    {
                        "title": "When was it made?",
                        "text": "New, vintage and antique are different markets with different expectations.",
                    },
                    {
                        "title": "What are the materials?",
                        "text": "Ask about ground cloth, embroidery thread, metallic components and dyes.",
                    },
                    {
                        "title": "Is any part machine-worked?",
                        "text": "Mixed processes are common. Honest disclosure is the issue, not the machine itself.",
                    },
                    {
                        "title": "Has it been repaired or altered?",
                        "text": "Repair can be part of an object's life. Undisclosed repair is a problem.",
                    },
                    {
                        "title": "Can I see the reverse?",
                        "text": "The back shows construction, knots, carried threads and sometimes later patches.",
                    },
                    {
                        "title": "Can I see the edges?",
                        "text": "Edges reveal finishing methods, wear and sometimes a later remounting.",
                    },
                    {
                        "title": "How was it stored?",
                        "text": "Light, damp, insects and folding all leave evidence.",
                    },
                    {
                        "title": "What is the return policy?",
                        "text": "A serious seller should tell you what happens if the object is not as described.",
                    },
                ]
            ),
            h2("What the price can and cannot tell you"),
            p(
                "Price is information about a market, not a certificate of "
                "quality. A low price may reflect a small object, a modern "
                "souvenir, a damaged piece or an uncertain attribution. A high "
                "price may reflect rarity, provenance, labour, fashion or a "
                "seller's confidence. Ask what the price is based on before "
                "using it as evidence."
            ),
            h2("Materials and condition"),
            table(
                ["Look for", "Why it matters", "What to ask"],
                [
                    [
                        "Ground cloth",
                        "Silk, cotton, hemp and synthetic cloth age differently",
                        "Is the ground original to the embroidery?",
                    ],
                    [
                        "Thread",
                        "Silk floss, cotton and metallic thread have different sheen and fragility",
                        "Are there repairs or replacement threads?",
                    ],
                    [
                        "Dyes",
                        "Some historic dyes fade or bleed; some modern dyes are stable",
                        "Has the piece been washed or exposed to light?",
                    ],
                    [
                        "Edges",
                        "Finishing and wear reveal use and later intervention",
                        "Is the border original or remounted?",
                    ],
                    [
                        "Reverse",
                        "Construction evidence is concentrated here",
                        "Can you send a clear photograph of the back?",
                    ],
                ],
                "Material questions worth asking before a purchase.",
            ),
            h2("Red flags"),
            bullets(
                [
                    "A named “master” with no verifiable source, exhibition record or workshop.",
                    "A specific ethnic or regional attribution with no explanation of how it was established.",
                    "A price justified only by the word “hand-made.”",
                    "Refusal to show the reverse, the edges or a detail at raking light.",
                    "A story that changes when you ask the same question twice.",
                    "“Ancient” or “rare” used without a date, a collection history or a comparable object.",
                ]
            ),
            callout(
                "Buying is a relationship",
                (
                    "If you can, buy from a maker or a workshop with a visible "
                    "practice. Ask how the price is divided between materials, "
                    "labour and the seller. A transaction that supports the "
                    "continuation of the craft is worth more than a bargain "
                    "that depends on hiding its origin."
                ),
                "note",
            ),
            h2("Supporting living practice"),
            p(
                "The strongest market for a craft is not a market for "
                "antiques. It is a market in which new work can be commissioned, "
                "paid for fairly and allowed to change. That does not mean "
                "every new object is good. It means the question “who made this, "
                "and under what conditions?” belongs in every purchase, not only "
                "in the collector's market."
            ),
            h2("Continue"),
            link_cards(
                [
                    {
                        "kicker": "Guide",
                        "title": "Hand or machine?",
                        "description": "A visual checklist for reading construction.",
                        "url": "/guides/authenticity/embroidery/",
                    },
                    {
                        "kicker": "Craft dossier",
                        "title": "Embroidery",
                        "description": "The techniques and regional traditions behind the market.",
                        "url": "/crafts/embroidery/",
                    },
                    {
                        "kicker": "Source register",
                        "title": "Research sources",
                        "description": "The studies this guide is built on.",
                        "url": "/sources/",
                    },
                ]
            ),
        ],
        sources=["zhang2019", "shi2017", "su2024", "luo2012"],
        related=[
            {
                "title": "Hand or machine?",
                "url": "/guides/authenticity/embroidery/",
                "kicker": "Guide",
            },
            {
                "title": "Chaozhou raised gold",
                "url": "/crafts/embroidery/regions/guangdong/",
                "kicker": "Region",
            },
            {
                "title": "Hui'an dress",
                "url": "/crafts/embroidery/regions/fujian/",
                "kicker": "Region",
            },
        ],
        faq=[
            {
                "q": "How can I tell whether an embroidery is old?",
                "a": (
                    "Age is shown by materials, wear, repairs, fading and "
                    "construction, not by style alone. A date range should be "
                    "supported by several kinds of evidence."
                ),
            },
            {
                "q": "Is it better to buy an antique or a new piece?",
                "a": (
                    "They are different markets. An antique carries a material "
                    "history and conservation needs; a new piece can support a "
                    "living maker. Decide which relationship you want."
                ),
            },
            {
                "q": "What should I ask for in an online listing?",
                "a": (
                    "Ask for the reverse, edges, material description, maker or "
                    "workshop, date range, repair history and return policy. "
                    "Clear photographs in raking light are especially useful."
                ),
            },
        ],
    )
)
