# مكتبة pygmsh للغة APL

توليد الشبكات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygmsh`.

## التثبيت

```
عمار مكتبة تحميل pygmsh
```

أو من داخل مشروعك:

```apl
استورد pygmsh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygmsh`، فلازم تكون متسطبة:

```
pip install pygmsh
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 98، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بايغمش_جيو_جيوميتري_جيوميتري` | `pygmsh.geo.geometry.Geometry` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_بال` | `pygmsh.geo.geometry.Geometry.add_ball` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_بوكس` | `pygmsh.geo.geometry.Geometry.add_box` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_بيب` | `pygmsh.geo.geometry.Geometry.add_pipe` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_توروس` | `pygmsh.geo.geometry.Geometry.add_torus` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_ريكتانجل` | `pygmsh.geo.geometry.Geometry.add_rectangle` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_سيركل` | `pygmsh.geo.geometry.Geometry.add_circle` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_أضف_يليبسويد` | `pygmsh.geo.geometry.Geometry.add_ellipsoid` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_تويست` | `pygmsh.geo.geometry.Geometry.twist` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_ريفولف` | `pygmsh.geo.geometry.Geometry.revolve` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_ين_سورفاك` | `pygmsh.geo.geometry.Geometry.in_surface` | دالة |
| `بايغمش_جيو_جيوميتري_جيوميتري_ين_فولوم` | `pygmsh.geo.geometry.Geometry.in_volume` | دالة |
| `بايغمش_جيو_جيوميتري_سيركل` | `pygmsh.geo.geometry.Circle` | دالة |
| `بايغمش_جيو_دومي_دومي` | `pygmsh.geo.dummy.Dummy` | دالة |
| `بايغمش_كومون_بسبلين_B_سبلين` | `pygmsh.common.bspline.BSpline` | دالة |
| `بايغمش_كومون_بلان_سورفاك_بلان_سورفاك` | `pygmsh.common.plane_surface.PlaneSurface` | دالة |
| `بايغمش_كومون_بوليجون_بوليجون` | `pygmsh.common.polygon.Polygon` | دالة |
| `بايغمش_كومون_بوينت_بوينت` | `pygmsh.common.point.Point` | دالة |
| `بايغمش_كومون_بيزير_بيزير` | `pygmsh.common.bezier.Bezier` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري` | `pygmsh.common.geometry.CommonGeometry` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_باونداري_لير` | `pygmsh.common.geometry.CommonGeometry.add_boundary_layer` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بسبلين` | `pygmsh.common.geometry.CommonGeometry.add_bspline` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بلان_سورفاك` | `pygmsh.common.geometry.CommonGeometry.add_plane_surface` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بوليجون` | `pygmsh.common.geometry.CommonGeometry.add_polygon` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بوينت` | `pygmsh.common.geometry.CommonGeometry.add_point` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_بيزير` | `pygmsh.common.geometry.CommonGeometry.add_bezier` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سبلين` | `pygmsh.common.geometry.CommonGeometry.add_spline` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سطر` | `pygmsh.common.geometry.CommonGeometry.add_line` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سورفاك` | `pygmsh.common.geometry.CommonGeometry.add_surface` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سورفاك_لوب` | `pygmsh.common.geometry.CommonGeometry.add_surface_loop` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_سيركل_ارك` | `pygmsh.common.geometry.CommonGeometry.add_circle_arc` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_فولوم` | `pygmsh.common.geometry.CommonGeometry.add_volume` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_فيسيكال` | `pygmsh.common.geometry.CommonGeometry.add_physical` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_كورف_لوب` | `pygmsh.common.geometry.CommonGeometry.add_curve_loop` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_أضف_يليبس_ارك` | `pygmsh.common.geometry.CommonGeometry.add_ellipse_arc` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_احذف` | `pygmsh.common.geometry.CommonGeometry.remove` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_انسخ` | `pygmsh.common.geometry.CommonGeometry.copy` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ترانسلات` | `pygmsh.common.geometry.CommonGeometry.translate` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_جينيرات_ميش` | `pygmsh.common.geometry.CommonGeometry.generate_mesh` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_دوّر` | `pygmsh.common.geometry.CommonGeometry.rotate` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ديلات` | `pygmsh.common.geometry.CommonGeometry.dilate` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ساف_جيوميتري` | `pygmsh.common.geometry.CommonGeometry.save_geometry` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_سيميتريز` | `pygmsh.common.geometry.CommonGeometry.symmetrize` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_سينتشرونيز` | `pygmsh.common.geometry.CommonGeometry.synchronize` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_باكجراوند_ميش` | `pygmsh.common.geometry.CommonGeometry.set_background_mesh` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ترانسفينيت_سورفاك` | `pygmsh.common.geometry.CommonGeometry.set_transfinite_surface` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ترانسفينيت_فولوم` | `pygmsh.common.geometry.CommonGeometry.set_transfinite_volume` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ترانسفينيت_كورف` | `pygmsh.common.geometry.CommonGeometry.set_transfinite_curve` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ريكومبينيد_سورفاسيس` | `pygmsh.common.geometry.CommonGeometry.set_recombined_surfaces` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ضبط_ميش_حجم_رد_نداء` | `pygmsh.common.geometry.CommonGeometry.set_mesh_size_callback` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ميرور` | `pygmsh.common.geometry.CommonGeometry.mirror` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_يكسترود` | `pygmsh.common.geometry.CommonGeometry.extrude` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ين_سورفاك` | `pygmsh.common.geometry.CommonGeometry.in_surface` | دالة |
| `بايغمش_كومون_جيوميتري_كومون_جيوميتري_ين_فولوم` | `pygmsh.common.geometry.CommonGeometry.in_volume` | دالة |
| `بايغمش_كومون_حجم_فيلد_باونداري_لير` | `pygmsh.common.size_field.BoundaryLayer` | دالة |
| `بايغمش_كومون_حجم_فيلد_باونداري_لير_يكسيك` | `pygmsh.common.size_field.BoundaryLayer.exec` | دالة |
| `بايغمش_كومون_حجم_فيلد_ضبط_باكجراوند_ميش` | `pygmsh.common.size_field.SetBackgroundMesh` | دالة |
| `بايغمش_كومون_حجم_فيلد_ضبط_باكجراوند_ميش_يكسيك` | `pygmsh.common.size_field.SetBackgroundMesh.exec` | دالة |
| `بايغمش_كومون_دومي_دومي` | `pygmsh.common.dummy.Dummy` | دالة |
| `بايغمش_كومون_سبلين_سبلين` | `pygmsh.common.spline.Spline` | دالة |
| `بايغمش_كومون_سطر_أساس_سطر_أساس` | `pygmsh.common.line_base.LineBase` | دالة |
| `بايغمش_كومون_سطر_سطر` | `pygmsh.common.line.Line` | دالة |
| `بايغمش_كومون_سورفاك_سورفاك` | `pygmsh.common.surface.Surface` | دالة |
| `بايغمش_كومون_سورفاك_لوب_سورفاك_لوب` | `pygmsh.common.surface_loop.SurfaceLoop` | دالة |
| `بايغمش_كومون_سيركل_ارك_سيركل_ارك` | `pygmsh.common.circle_arc.CircleArc` | دالة |
| `بايغمش_كومون_فولوم_فولوم` | `pygmsh.common.volume.Volume` | دالة |
| `بايغمش_كومون_كورف_لوب_كورف_لوب` | `pygmsh.common.curve_loop.CurveLoop` | دالة |
| `بايغمش_كومون_يليبس_ارك_يليبس_ارك` | `pygmsh.common.ellipse_arc.EllipseArc` | دالة |
| `بايغمش_هيلبيرس_اكتب` | `pygmsh.helpers.write` | دالة |
| `بايغمش_هيلبيرس_روتاتيون_ماتريكس` | `pygmsh.helpers.rotation_matrix` | دالة |
| `بايغمش_هيلبيرس_ورينت_أسطر` | `pygmsh.helpers.orient_lines` | دالة |
| `بايغمش_هيلبيرس_يكستراكت_إلى_ميشيو` | `pygmsh.helpers.extract_to_meshio` | دالة |
| `بايغمش_وك_بال_بال` | `pygmsh.occ.ball.Ball` | دالة |
| `بايغمش_وك_بوكس_بوكس` | `pygmsh.occ.box.Box` | دالة |
| `بايغمش_وك_توروس_توروس` | `pygmsh.occ.torus.Torus` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري` | `pygmsh.occ.geometry.Geometry` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_بال` | `pygmsh.occ.geometry.Geometry.add_ball` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_بوكس` | `pygmsh.occ.geometry.Geometry.add_box` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_توروس` | `pygmsh.occ.geometry.Geometry.add_torus` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_ديسك` | `pygmsh.occ.geometry.Geometry.add_disk` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_ريكتانجل` | `pygmsh.occ.geometry.Geometry.add_rectangle` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_سيليندير` | `pygmsh.occ.geometry.Geometry.add_cylinder` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_كون` | `pygmsh.occ.geometry.Geometry.add_cone` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_ويدج` | `pygmsh.occ.geometry.Geometry.add_wedge` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_أضف_يليبسويد` | `pygmsh.occ.geometry.Geometry.add_ellipsoid` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_بولين_اتحاد` | `pygmsh.occ.geometry.Geometry.boolean_union` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_بولين_تقاطع` | `pygmsh.occ.geometry.Geometry.boolean_intersection` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_بولين_فراجمينتس` | `pygmsh.occ.geometry.Geometry.boolean_fragments` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_بولين_فرق` | `pygmsh.occ.geometry.Geometry.boolean_difference` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_ريفولف` | `pygmsh.occ.geometry.Geometry.revolve` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_فورك_اوتوارد_نورمالس` | `pygmsh.occ.geometry.Geometry.force_outward_normals` | دالة |
| `بايغمش_وك_جيوميتري_جيوميتري_يمبورت_شابيس` | `pygmsh.occ.geometry.Geometry.import_shapes` | دالة |
| `بايغمش_وك_دومي_دومي` | `pygmsh.occ.dummy.Dummy` | دالة |
| `بايغمش_وك_ديسك_ديسك` | `pygmsh.occ.disk.Disk` | دالة |
| `بايغمش_وك_ريكتانجل_ريكتانجل` | `pygmsh.occ.rectangle.Rectangle` | دالة |
| `بايغمش_وك_سيليندير_سيليندير` | `pygmsh.occ.cylinder.Cylinder` | دالة |
| `بايغمش_وك_كون_كون` | `pygmsh.occ.cone.Cone` | دالة |
| `بايغمش_وك_ويدج_ويدج` | `pygmsh.occ.wedge.Wedge` | دالة |
