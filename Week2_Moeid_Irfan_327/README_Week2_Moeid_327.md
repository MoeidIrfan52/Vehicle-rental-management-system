# Week 2 - Moeid Irfan (327): Rental and Vehicle Availability Integration

## Files
- `backend/rental_module.py`: rental model, IDs, date validation and status.
- `file_handling/rental_storage.py`: JSON rental persistence and duplicate ID checking.
- `frontend/rental_ui.py`: selects only available vehicles and displays saved rental records.

## Integration
Copy these files into the same paths in the project repository on Moeid's branch. This UI imports `load_vehicles` from `file_handling/vehicle_storage.py`, so merge Faiz's Week 2 vehicle storage changes into `develop` before testing the integrated rental screen, or test after pulling `develop`.

Keep existing JSON data files; the storage code creates a file only when it is missing.

## Test
Run the project's Streamlit entry point. Check that unavailable vehicles do not appear in the dropdown and that a valid rental is saved to `data/rentals.json`.
