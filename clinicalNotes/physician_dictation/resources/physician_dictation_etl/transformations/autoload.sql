CREATE OR REFRESH STREAMING TABLE clinicial_notes_bronze AS 
SELECT 
  _metadata as file_metadata
  ,current_datetime() as ingestion_timestamp
  ,*
FROM STREAM read_files(
  "/Volumes/shaip_physician_dictation_data_family_medicine/physiciandictationspeech(&transcript)/familymedicine"
  ,format => "json"
  ,singleVariantColumn => variant_data
)