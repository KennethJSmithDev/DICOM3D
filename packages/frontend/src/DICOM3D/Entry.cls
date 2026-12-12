/// Native authentication entry for the security-protected static viewer.
Class DICOM3D.Entry Extends %CSP.Page
{

/// Staging binds the entry link to the exact generated HTML, not a release label.
Parameter VIEWERBUILD = "9af552d4b09e6729b7580600644208e8b9acdf3db4714d8c102790fec0779d85";

ClassMethod OnPreHTTP() As %Boolean
{
    Set %response.Expires = 0
    If $Data(%request.Data("fhirSource",1)) || $Data(%request.Data("fhirStudy",1)) {
        Set %response.ContentType = "application/json"
        Do %response.SetHeader("Cache-Control", "no-store")
        Do %response.SetHeader("X-Content-Type-Options", "nosniff")
        Set binding = ""
        If (%request.Method="GET") && ('$Data(%request.Data("fhirSource",2))) && ('$Data(%request.Data("fhirStudy",2))) {
            Set binding = ##class(DICOM3D.Binding).ResolveFhir($Get(%request.Data("fhirSource",1)),$Get(%request.Data("fhirStudy",1)))
        }
        If binding="" Set %response.Status = "404 Not Found"
        // Keep the checked result only for this request, across the HTTP header/body callbacks.
        Set %request.Data("%dicom3dBinding",1) = binding
        Quit 1
    }
    Do %response.SetHeader("Cache-Control", "private, no-cache")
    Quit 1
}

ClassMethod OnPage() As %Status
{
    If $Data(%request.Data("fhirSource",1)) || $Data(%request.Data("fhirStudy",1)) {
        Write $Get(%request.Data("%dicom3dBinding",1))
        Quit $$$OK
    }
    Write "<!doctype html><html lang='en'><meta charset='utf-8'><title>DICOM3D</title>"
    Write "<h1>DICOM3D</h1><p>Research software. Not for clinical use.</p>"
    Write "<p><a href='reference.html?build=",..#VIEWERBUILD,"'>Open DICOM3D viewer</a></p></html>"
    Quit $$$OK
}

}
