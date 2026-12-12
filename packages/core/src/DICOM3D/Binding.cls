/// Backend binding contract for source-authorized imaging references.
Class DICOM3D.Binding Extends %RegisteredObject
{

/// The grant belongs to the signed-in reader. The FHIR repository independently
/// authenticates the reader and authorizes the requested ImagingStudy.
ClassMethod ResolveFhir(sourceId As %String, studyId As %String) As %String
{
    If ($Username="") || ($ZConvert($Username,"L")="unknownuser") Quit ""
    If '$Match(sourceId,"[A-Za-z0-9_-]{1,64}") Quit ""
    If '$Match(studyId,"[A-Za-z0-9.-]{1,64}") Quit ""
    If (studyId=".") || (studyId="..") Quit ""
    Set binding = $Get(^DICOM3DFHIR("reader",$Username,sourceId,studyId))
    If '$ListValid(binding) Quit ""
    If $ListLength(binding)'=2 Quit ""
    Set path = $ListGet(binding,1), version = $ListGet(binding,2)
    If ($Length(path)>256) || ('$Match(path,"(/[A-Za-z0-9_-]+)*/fhir(/(r4|r4b|r5))?")) Quit ""
    If (version'="4.0.1") && (version'="4.3.0") && (version'="5.0.0") Quit ""
    Set body = {}
    Do body.%Set("reader",$Username)
    Do body.%Set("sourceId",sourceId)
    Do body.%Set("studyId",studyId)
    Do body.%Set("path",path)
    Do body.%Set("fhirVersion",version)
    Quit body.%ToJSON()
}

}
