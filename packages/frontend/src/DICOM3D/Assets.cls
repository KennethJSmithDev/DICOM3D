/// Verify the package-owned public viewer against the generated 0.8.5 asset contract.
Class DICOM3D.Assets Extends %RegisteredObject
{

ClassMethod Verify(root As %String, manifestPath As %String) As %Status [ Language = python ]
{
    import hashlib, json, os, re, stat
    import iris

    try:
        root = os.path.abspath(root)
        manifest_path = os.path.abspath(manifestPath)

        def check_path(path):
            current = path
            while True:
                info = os.lstat(current)
                if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
                    raise ValueError("linked path refused")
                parent = os.path.dirname(current)
                if parent == current:
                    break
                current = parent

        check_path(root)
        check_path(manifest_path)
        with open(manifest_path, "rb") as stream:
            raw = stream.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError("asset contract exceeds bounded size")
        contract = json.loads(raw)
        if contract.get("schema") != "dicom3d-ipm-assets/v1" or contract.get("version") != "0.8.5":
            raise ValueError("asset contract identity differs")
        records = contract.get("files")
        if not isinstance(records, dict) or not records:
            raise ValueError("asset contract has no files")

        for name, record in records.items():
            if not re.fullmatch(r"[A-Za-z0-9_./-]+", name) or any(p in ("", ".", "..") for p in name.split("/")):
                raise ValueError("invalid asset path")
            path = os.path.join(root, *name.split("/"))
            check_path(path)
            digest = hashlib.sha256()
            with open(path, "rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            if os.path.getsize(path) != record["bytes"] or digest.hexdigest() != record["sha256"]:
                raise ValueError("asset identity mismatch: " + name)
        return 1
    except Exception as error:
        return iris.cls("%SYSTEM.Status").Error(
            5001, "DICOM3D package-owned assets unavailable or invalid: " + str(error)
        )
}

}
