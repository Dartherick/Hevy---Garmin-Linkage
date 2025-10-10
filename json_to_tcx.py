from datetime import datetime
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom

def hevy_to_tcx(workout, output_tcx_path):
    """
    workout: dict containing a single Hevy workout
    output_tcx_path: path to save the TCX file
    """

    # Create root TCX structure
    tcx = Element('TrainingCenterDatabase', xmlns="http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2")
    activities = SubElement(tcx, 'Activities')

    # Set Sport based on type (default to StrengthTraining if unknown)
    sport_type = "StrengthTraining"  # You can adjust this if you know the workout type
    activity = SubElement(activities, 'Activity', Sport=sport_type)
    
    # Add workout name so Garmin displays it
    SubElement(activity, 'Name').text = workout['title']

    dt = datetime.fromisoformat(workout['start_time'].replace('Z', '+00:00'))
    SubElement(activity, 'Id').text = dt.isoformat()

    lap = SubElement(activity, 'Lap', StartTime=dt.isoformat())
    SubElement(lap, 'TotalTimeSeconds').text = str(
        (datetime.fromisoformat(workout['end_time'].replace('Z', '+00:00')) - dt).total_seconds()
    )
    SubElement(lap, 'DistanceMeters').text = "0"
    SubElement(lap, 'Calories').text = "0"
    SubElement(lap, 'Intensity').text = "Active"
    SubElement(lap, 'TriggerMethod').text = "Manual"

    # Summarize exercises in notes
    notes_text = f"Workout: {workout['title']}\n"
    for ex in workout['exercises']:
        notes_text += f"\n{ex['title']}:\n"
        for s in ex['sets']:
            notes_text += f"  - {s.get('type','')} | {s.get('weight_kg','')} kg x {s.get('reps','')} reps\n"
    SubElement(lap, 'Notes').text = notes_text

    # Pretty print XML
    xml_str = minidom.parseString(tostring(tcx)).toprettyxml(indent="  ")
    with open(output_tcx_path, 'w', encoding='utf-8') as f:
        f.write(xml_str)

    print(f"TCX summary exported to {output_tcx_path}")
