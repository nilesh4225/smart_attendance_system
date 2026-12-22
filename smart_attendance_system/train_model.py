
import os
import cv2
import pickle
import face_recognition


# Base Path
BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "student_images"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "face_model.pkl"
)


def train_model():

    known_faces = []
    known_names = []

    print("\nTraining Started....\n")

    # Check dataset folder
    if not os.path.exists(DATASET_PATH):
        print("Dataset folder not found!")
        return

    # Loop through students
    for student_folder in os.listdir(DATASET_PATH):

        student_path = os.path.join(
            DATASET_PATH,
            student_folder
        )

        # Skip files
        if not os.path.isdir(student_path):
            continue

        student_name = student_folder

        print(f"Processing: {student_name}")

        # Loop through images
        for image_name in os.listdir(student_path):

            image_path = os.path.join(
                student_path,
                image_name
            )

            try:
                image = cv2.imread(image_path)

                if image is None:
                    print(f"Invalid image: {image_name}")
                    continue

                rgb_image = cv2.cvtColor(
                    image,
                    cv2.COLOR_BGR2RGB
                )

                # Face encoding
                face_encodings = (
                    face_recognition.face_encodings(
                        rgb_image
                    )
                )

                if len(face_encodings) > 0:

                    known_faces.append(
                        face_encodings[0]
                    )

                    known_names.append(
                        student_name
                    )

                else:
                    print(
                        f"No face found: {image_name}"
                    )

            except Exception as e:

                print(
                    f"Error: {image_name} - {e}"
                )

    # Create models folder if not exists
    os.makedirs(
        os.path.dirname(MODEL_PATH),
        exist_ok=True
    )

    # Save model
    model_data = {
        "encodings": known_faces,
        "names": known_names
    }

    with open(MODEL_PATH, "wb") as file:

        pickle.dump(
            model_data,
            file
        )

    print("\nTraining Complete!")

    print(
        f"Total Faces Trained: {len(known_names)}"
    )


if __name__ == "__main__":
    train_model()
