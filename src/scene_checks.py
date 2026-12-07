from dataclasses import dataclass
from pymxs import runtime as rt

# =====================================================
# RESULTATMODELL
# =====================================================

@dataclass
class SceneReport:
    has_anim_layers: bool
    layer_zero_objects: int
    root_objects: int
    materials_ok: bool

# =====================================================
# MATERIAL
# =====================================================

class MaterialCollector:
    ALLOWED = {
        rt.VRayMtl,
        rt.VRayBlendMtl,
        rt.VRayBumpMtl,
        rt.VRay2SidedMtl,
        rt.VRayCarPaintMtl,
        rt.VRayLightMtl,
    }

    @classmethod
    def collect(cls, material, materials):
        if material is None:
            return

        if rt.classof(material) == rt.MultiMaterial:

            for sub_material in material:
                cls.collect(sub_material, materials)

        else:

            materials.add(material)

    @classmethod
    def validate_scene_materials(cls):
        materials = set()

        for obj in rt.objects:

            if getattr(obj, "material", None):

                cls.collect(obj.material, materials)

        for material in materials:

            if rt.classof(material) not in cls.ALLOWED:

                return False

        return True



# =====================================================
# SCENE ANALYZER
# =====================================================

class SceneAnalyzer:
    @staticmethod
    def load_scene(filepath: str):
        print(f"Loading scene: {filepath}")

        rt.loadMaxFile(
            filepath,
            useFileUnits=True,
            quiet=True
        )

    @staticmethod
    def has_animation_layers():
        try:
            layers = rt.getProperty(
                rt.trackviewnodes.Anim_Layer_Control_Manager.controller,
                rt.Name("animlayers")
            )
            return layers.count > 0

        except Exception:
            return False

    @staticmethod
    def count_layer_zero():
        layer = rt.LayerManager.getLayerFromName("0")

        if not layer:
            return 0

        nodes = rt.Array()
        layer.nodes(nodes)

        return nodes.count

    @staticmethod
    def count_root_objects():
        count = 0

        for obj in rt.objects:

            if obj.parent is None:

                count += 1

        return count

    @classmethod
    def analyze(cls, filepath):
        cls.load_scene(filepath)

        return SceneReport(
            has_anim_layers=cls.has_animation_layers(),
            layer_zero_objects=cls.count_layer_zero(),
            root_objects=cls.count_root_objects(),
            materials_ok=MaterialCollector.validate_scene_materials()
        )

