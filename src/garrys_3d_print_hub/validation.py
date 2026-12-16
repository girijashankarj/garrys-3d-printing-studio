def validate_stl(path):
    try:
        import trimesh
    except ImportError as exc:
        raise RuntimeError('Install the optional quality extra: pip install -e .[quality]') from exc
    mesh=trimesh.load_mesh(path,process=False)
    ext=[float(x) for x in mesh.extents]
    result={'path':str(path),'bounds_mm':mesh.bounds.tolist(),'size_mm':ext,'volume_mm3':float(mesh.volume),'watertight':bool(mesh.is_watertight),'components':len(mesh.split(only_watertight=False)),'warnings':[]}
    if not mesh.is_watertight: result['warnings'].append('mesh is not watertight; inspect and repair before production')
    return result
