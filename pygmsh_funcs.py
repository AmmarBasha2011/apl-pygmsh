"""مولّد تلقائياً — مكتبة pygmsh لـ APL.

توليد الشبكات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygmsh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGMSH_FUNCS = {
    "بايغمش_جيو_جيوميتري_جيوميتري": "pygmsh.geo.geometry.Geometry",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_بال": "pygmsh.geo.geometry.Geometry.add_ball",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_بوكس": "pygmsh.geo.geometry.Geometry.add_box",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_بيب": "pygmsh.geo.geometry.Geometry.add_pipe",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_توروس": "pygmsh.geo.geometry.Geometry.add_torus",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_ريكتانجل": "pygmsh.geo.geometry.Geometry.add_rectangle",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_سيركل": "pygmsh.geo.geometry.Geometry.add_circle",
    "بايغمش_جيو_جيوميتري_جيوميتري_أضف_يليبسويد": "pygmsh.geo.geometry.Geometry.add_ellipsoid",
    "بايغمش_جيو_جيوميتري_جيوميتري_تويست": "pygmsh.geo.geometry.Geometry.twist",
    "بايغمش_جيو_جيوميتري_جيوميتري_ريفولف": "pygmsh.geo.geometry.Geometry.revolve",
    "بايغمش_جيو_جيوميتري_جيوميتري_ين_سورفاك": "pygmsh.geo.geometry.Geometry.in_surface",
    "بايغمش_جيو_جيوميتري_جيوميتري_ين_فولوم": "pygmsh.geo.geometry.Geometry.in_volume",
    "بايغمش_جيو_جيوميتري_سيركل": "pygmsh.geo.geometry.Circle",
    "بايغمش_جيو_دومي_دومي": "pygmsh.geo.dummy.Dummy",
    "بايغمش_كومون_بسبلين_B_سبلين": "pygmsh.common.bspline.BSpline",
    "بايغمش_كومون_بلان_سورفاك_بلان_سورفاك": "pygmsh.common.plane_surface.PlaneSurface",
    "بايغمش_كومون_بوليجون_بوليجون": "pygmsh.common.polygon.Polygon",
    "بايغمش_كومون_بوينت_بوينت": "pygmsh.common.point.Point",
    "بايغمش_كومون_بيزير_بيزير": "pygmsh.common.bezier.Bezier",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري": "pygmsh.common.geometry.CommonGeometry",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_باونداري_لير": "pygmsh.common.geometry.CommonGeometry.add_boundary_layer",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بسبلين": "pygmsh.common.geometry.CommonGeometry.add_bspline",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بلان_سورفاك": "pygmsh.common.geometry.CommonGeometry.add_plane_surface",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بوليجون": "pygmsh.common.geometry.CommonGeometry.add_polygon",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بوينت": "pygmsh.common.geometry.CommonGeometry.add_point",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بيزير": "pygmsh.common.geometry.CommonGeometry.add_bezier",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سبلين": "pygmsh.common.geometry.CommonGeometry.add_spline",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سطر": "pygmsh.common.geometry.CommonGeometry.add_line",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سورفاك": "pygmsh.common.geometry.CommonGeometry.add_surface",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سورفاك_لوب": "pygmsh.common.geometry.CommonGeometry.add_surface_loop",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سيركل_ارك": "pygmsh.common.geometry.CommonGeometry.add_circle_arc",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_فولوم": "pygmsh.common.geometry.CommonGeometry.add_volume",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_فيسيكال": "pygmsh.common.geometry.CommonGeometry.add_physical",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_كورف_لوب": "pygmsh.common.geometry.CommonGeometry.add_curve_loop",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_يليبس_ارك": "pygmsh.common.geometry.CommonGeometry.add_ellipse_arc",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_احذف": "pygmsh.common.geometry.CommonGeometry.remove",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_انسخ": "pygmsh.common.geometry.CommonGeometry.copy",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ترانسلات": "pygmsh.common.geometry.CommonGeometry.translate",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_جينيرات_ميش": "pygmsh.common.geometry.CommonGeometry.generate_mesh",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_دوّر": "pygmsh.common.geometry.CommonGeometry.rotate",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ديلات": "pygmsh.common.geometry.CommonGeometry.dilate",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ساف_جيوميتري": "pygmsh.common.geometry.CommonGeometry.save_geometry",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_سيميتريز": "pygmsh.common.geometry.CommonGeometry.symmetrize",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_سينتشرونيز": "pygmsh.common.geometry.CommonGeometry.synchronize",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_باكجراوند_ميش": "pygmsh.common.geometry.CommonGeometry.set_background_mesh",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ترانسفينيت_سورفاك": "pygmsh.common.geometry.CommonGeometry.set_transfinite_surface",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ترانسفينيت_فولوم": "pygmsh.common.geometry.CommonGeometry.set_transfinite_volume",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ترانسفينيت_كورف": "pygmsh.common.geometry.CommonGeometry.set_transfinite_curve",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ريكومبينيد_سورفاسيس": "pygmsh.common.geometry.CommonGeometry.set_recombined_surfaces",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ميش_حجم_رد_نداء": "pygmsh.common.geometry.CommonGeometry.set_mesh_size_callback",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ميرور": "pygmsh.common.geometry.CommonGeometry.mirror",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_يكسترود": "pygmsh.common.geometry.CommonGeometry.extrude",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ين_سورفاك": "pygmsh.common.geometry.CommonGeometry.in_surface",
    "بايغمش_كومون_جيوميتري_كومون_جيوميتري_ين_فولوم": "pygmsh.common.geometry.CommonGeometry.in_volume",
    "بايغمش_كومون_حجم_فيلد_باونداري_لير": "pygmsh.common.size_field.BoundaryLayer",
    "بايغمش_كومون_حجم_فيلد_باونداري_لير_يكسيك": "pygmsh.common.size_field.BoundaryLayer.exec",
    "بايغمش_كومون_حجم_فيلد_ضبط_باكجراوند_ميش": "pygmsh.common.size_field.SetBackgroundMesh",
    "بايغمش_كومون_حجم_فيلد_ضبط_باكجراوند_ميش_يكسيك": "pygmsh.common.size_field.SetBackgroundMesh.exec",
    "بايغمش_كومون_دومي_دومي": "pygmsh.common.dummy.Dummy",
    "بايغمش_كومون_سبلين_سبلين": "pygmsh.common.spline.Spline",
    "بايغمش_كومون_سطر_أساس_سطر_أساس": "pygmsh.common.line_base.LineBase",
    "بايغمش_كومون_سطر_سطر": "pygmsh.common.line.Line",
    "بايغمش_كومون_سورفاك_سورفاك": "pygmsh.common.surface.Surface",
    "بايغمش_كومون_سورفاك_لوب_سورفاك_لوب": "pygmsh.common.surface_loop.SurfaceLoop",
    "بايغمش_كومون_سيركل_ارك_سيركل_ارك": "pygmsh.common.circle_arc.CircleArc",
    "بايغمش_كومون_فولوم_فولوم": "pygmsh.common.volume.Volume",
    "بايغمش_كومون_كورف_لوب_كورف_لوب": "pygmsh.common.curve_loop.CurveLoop",
    "بايغمش_كومون_يليبس_ارك_يليبس_ارك": "pygmsh.common.ellipse_arc.EllipseArc",
    "بايغمش_هيلبيرس_اكتب": "pygmsh.helpers.write",
    "بايغمش_هيلبيرس_روتاتيون_ماتريكس": "pygmsh.helpers.rotation_matrix",
    "بايغمش_هيلبيرس_ورينت_أسطر": "pygmsh.helpers.orient_lines",
    "بايغمش_هيلبيرس_يكستراكت_إلى_ميشيو": "pygmsh.helpers.extract_to_meshio",
    "بايغمش_وك_بال_بال": "pygmsh.occ.ball.Ball",
    "بايغمش_وك_بوكس_بوكس": "pygmsh.occ.box.Box",
    "بايغمش_وك_توروس_توروس": "pygmsh.occ.torus.Torus",
    "بايغمش_وك_جيوميتري_جيوميتري": "pygmsh.occ.geometry.Geometry",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_بال": "pygmsh.occ.geometry.Geometry.add_ball",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_بوكس": "pygmsh.occ.geometry.Geometry.add_box",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_توروس": "pygmsh.occ.geometry.Geometry.add_torus",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_ديسك": "pygmsh.occ.geometry.Geometry.add_disk",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_ريكتانجل": "pygmsh.occ.geometry.Geometry.add_rectangle",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_سيليندير": "pygmsh.occ.geometry.Geometry.add_cylinder",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_كون": "pygmsh.occ.geometry.Geometry.add_cone",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_ويدج": "pygmsh.occ.geometry.Geometry.add_wedge",
    "بايغمش_وك_جيوميتري_جيوميتري_أضف_يليبسويد": "pygmsh.occ.geometry.Geometry.add_ellipsoid",
    "بايغمش_وك_جيوميتري_جيوميتري_بولين_اتحاد": "pygmsh.occ.geometry.Geometry.boolean_union",
    "بايغمش_وك_جيوميتري_جيوميتري_بولين_تقاطع": "pygmsh.occ.geometry.Geometry.boolean_intersection",
    "بايغمش_وك_جيوميتري_جيوميتري_بولين_فراجمينتس": "pygmsh.occ.geometry.Geometry.boolean_fragments",
    "بايغمش_وك_جيوميتري_جيوميتري_بولين_فرق": "pygmsh.occ.geometry.Geometry.boolean_difference",
    "بايغمش_وك_جيوميتري_جيوميتري_ريفولف": "pygmsh.occ.geometry.Geometry.revolve",
    "بايغمش_وك_جيوميتري_جيوميتري_فورك_اوتوارد_نورمالس": "pygmsh.occ.geometry.Geometry.force_outward_normals",
    "بايغمش_وك_جيوميتري_جيوميتري_يمبورت_شابيس": "pygmsh.occ.geometry.Geometry.import_shapes",
    "بايغمش_وك_دومي_دومي": "pygmsh.occ.dummy.Dummy",
    "بايغمش_وك_ديسك_ديسك": "pygmsh.occ.disk.Disk",
    "بايغمش_وك_ريكتانجل_ريكتانجل": "pygmsh.occ.rectangle.Rectangle",
    "بايغمش_وك_سيليندير_سيليندير": "pygmsh.occ.cylinder.Cylinder",
    "بايغمش_وك_كون_كون": "pygmsh.occ.cone.Cone",
    "بايغمش_وك_ويدج_ويدج": "pygmsh.occ.wedge.Wedge",
}

PYGMSH_CONSTS = {
}

IMPORT_MODULES = ['pygmsh', 'pygmsh.common.bezier', 'pygmsh.common.bspline', 'pygmsh.common.circle_arc', 'pygmsh.common.curve_loop', 'pygmsh.common.dummy', 'pygmsh.common.ellipse_arc', 'pygmsh.common.geometry', 'pygmsh.common.line', 'pygmsh.common.line_base', 'pygmsh.common.plane_surface', 'pygmsh.common.point', 'pygmsh.common.polygon', 'pygmsh.common.size_field', 'pygmsh.common.spline', 'pygmsh.common.surface', 'pygmsh.common.surface_loop', 'pygmsh.common.volume', 'pygmsh.geo.dummy', 'pygmsh.geo.geometry', 'pygmsh.helpers', 'pygmsh.occ.ball', 'pygmsh.occ.box', 'pygmsh.occ.cone', 'pygmsh.occ.cylinder', 'pygmsh.occ.disk', 'pygmsh.occ.dummy', 'pygmsh.occ.geometry', 'pygmsh.occ.rectangle', 'pygmsh.occ.torus', 'pygmsh.occ.wedge']
IMPORT_CHECK = r"(?<![\w.])(?:pygmsh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGMSH_HELP = [
    "# pygmsh - توليد الشبكات",
]

_PYGMSH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygmsh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGMSH_CONSTS:
        return PYGMSH_CONSTS[word]
    if word in PYGMSH_FUNCS:
        return PYGMSH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGMSH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGMSH_TOKEN.sub(_pygmsh_replace, text)
