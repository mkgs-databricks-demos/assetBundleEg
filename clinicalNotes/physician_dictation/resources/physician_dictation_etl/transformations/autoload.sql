CREATE OR REFRESH STREAMING TABLE clinicial_notes_bronze
TBLPROPERTIES (
 "delta.autoOptimize.optimizeWrite" = "true"
 ,"delta.autoOptimize.autoCompact" = "true"
 ,'delta.enableChangeDataFeed' = 'true'
 ,'delta.enableDeletionVectors' = 'true' 
 ,'delta.enableRowTracking' = 'true'
 ,'delta.feature.variantType-preview' = 'supported'
)
AS SELECT 
  _metadata as file_metadata
  ,current_timestamp() as ingestion_timestamp
  ,*
FROM STREAM read_files(
  "/Volumes/shaip_physician_dictation_data_family_medicine/physiciandictationspeech(&transcript)/familymedicine"
  ,format => "json"
  ,singleVariantColumn => "variant_data"
)