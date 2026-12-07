# Limitations

- **No ground truth:** counts are not compared with a manual count, so accuracy is unknown.
- **ID switches:** if a track is lost and gets a new ID, the vehicle can be counted twice.
- **Class flicker:** a vehicle may switch between car and truck across frames. It is counted under the class seen when it crosses.
- **COCO classes only:** local vehicles such as CNG, rickshaw or easy-bike need a fine-tuned model.
- **Horizontal line only:** angled roads need a polygon or a slanted line, which is planned.
