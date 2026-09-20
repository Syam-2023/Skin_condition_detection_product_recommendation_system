# \# Skin Condition Detection and Product Recommendation System

# 

# A web-based AI application that analyzes uploaded skin images, predicts the associated skin-condition category using a trained Convolutional Neural Network (CNN), and provides product and doctor information through a simple web interface.

# 

# > \*\*Note:\*\* This project is intended for educational and demonstration purposes only. The predictions should not be considered a medical diagnosis. Users should consult a qualified healthcare professional for medical advice.

# 

# \## Overview

# 

# The \*\*Skin Condition Detection and Product Recommendation System\*\* combines image classification with a web-based recommendation interface.

# 

# The application allows a user to upload a skin image. The image is processed and passed to a trained deep learning model, which predicts the corresponding skin-condition category. Based on the application data, relevant product and doctor information can then be displayed.

# 

# \## Features

# 

# \* Upload a skin image through a web interface

# \* Analyze the uploaded image using a trained CNN model

# \* Predict a skin-condition category

# \* Display prediction results

# \* Provide product information related to the predicted condition

# \* Provide doctor-related information

# \* Flask-based web application

# \* HTML/CSS-based user interface

# \* JSON-based product and doctor information

# 

# \## Technologies Used

# 

# | Technology | Purpose                                      |

# | ---------- | -------------------------------------------- |

# | Python     | Application and machine learning development |

# | Flask      | Web application backend                      |

# | TensorFlow | Deep learning framework                      |

# | Keras      | CNN model development                        |

# | CNN        | Skin-image classification                    |

# | HTML       | Web page structure                           |

# | CSS        | User interface styling                       |

# | JavaScript | Client-side functionality                    |

# | JSON       | Product and doctor data                      |

# | Pandas     | Dataset and metadata processing              |

# | HAM10000   | Skin-lesion image dataset                    |

# 

# \## Project Structure

# 

# ```text

# Skin\_condition\_detection\_product\_recommendation\_system/

# │

# ├── app.py

# ├── train\_model.py

# ├── merge.py

# │

# ├── doctors.json

# ├── products.json

# │

# ├── HAM10000\_metadata.csv

# ├── ISIC2018\_Task3\_Test\_GroundTruth.csv

# │

# ├── static/

# │   └── images/

# │       ├── doctor1.jpg

# │       ├── doctor2.jpg

# │       ├── doctor3.jpg

# │       ├── product1.jpg

# │       ├── product2.jpg

# │       ├── skin1.jpg

# │       └── skin2.jpg

# │

# ├── templates/

# │   ├── index.html

# │   └── about.html

# │

# ├── .gitignore

# └── README.md

# ```

# 

# \## How the Application Works

# 

# ```text

# User

# &#x20; │

# &#x20; ▼

# Upload Skin Image

# &#x20; │

# &#x20; ▼

# Flask Web Application

# &#x20; │

# &#x20; ▼

# Image Preprocessing

# &#x20; │

# &#x20; ▼

# Trained CNN Model

# &#x20; │

# &#x20; ▼

# Skin Condition Prediction

# &#x20; │

# &#x20; ├───────────────┐

# &#x20; ▼               ▼

# Product Data    Doctor Data

# &#x20; │               │

# &#x20; └───────┬───────┘

# &#x20;         ▼

# &#x20;    Results Page

# ```

# 

# \### Workflow

# 

# 1\. The user opens the web application.

# 2\. The user uploads a skin image.

# 3\. The Flask application receives the image.

# 4\. The image is processed into the format required by the trained model.

# 5\. The CNN model analyzes the image.

# 6\. The application obtains the predicted skin-condition category.

# 7\. Product and doctor information is retrieved from the application's data files.

# 8\. The results are displayed through the web interface.

# 

# \## Dataset

# 

# This project uses the \*\*HAM10000 (Human Against Machine with 10000 training images)\*\* dataset for skin-lesion image classification.

# 

# The project also contains dataset metadata files used during development and processing.

# 

# The complete image dataset is \*\*not included in this GitHub repository\*\* because of its large size.

# 

# \### Dataset Categories

# 

# The HAM10000 dataset contains images representing several common pigmented skin-lesion categories, including:

# 

# \* Melanocytic nevi

# \* Melanoma

# \* Benign keratosis-like lesions

# \* Basal cell carcinoma

# \* Actinic keratoses

# \* Vascular lesions

# \* Dermatofibroma

# 

# \## Machine Learning Model

# 

# The project uses a \*\*Convolutional Neural Network (CNN)\*\* for image classification.

# 

# The model was trained using skin-lesion images and corresponding metadata. During development, the model was saved in HDF5 format.

# 

# The trained model file:

# 

# ```text

# skin\_condition\_model.h5

# ```

# 

# is approximately \*\*135 MB\*\* and is therefore excluded from this repository using `.gitignore`.

# 

# \## Local Setup

# 

# \### Prerequisites

# 

# Make sure you have the following installed:

# 

# \* Python 3.x

# \* pip

# \* Git

# 

# \### 1. Clone the Repository

# 

# ```bash

# git clone https://github.com/Syam-2023/Skin\_condition\_detection\_product\_recommendation\_system.git

# ```

# 

# \### 2. Navigate to the Project

# 

# ```bash

# cd Skin\_condition\_detection\_product\_recommendation\_system

# ```

# 

# \### 3. Install Dependencies

# 

# Install the required Python packages:

# 

# ```bash

# pip install flask tensorflow pandas numpy

# ```

# 

# If additional packages are required by your local version of the project, install them before running the application.

# 

# \### 4. Add the Trained Model

# 

# Place the trained model file in the project root directory:

# 

# ```text

# skin\_condition\_model.h5

# ```

# 

# The model file is not included in this repository because of its size.

# 

# \### 5. Run the Application

# 

# ```bash

# python app.py

# ```

# 

# \### 6. Open the Application

# 

# After starting Flask, open the local address shown in the terminal, typically:

# 

# ```text

# http://127.0.0.1:5000/

# ```

# 

# \## Training the Model

# 

# The project includes a training script:

# 

# ```text

# train\_model.py

# ```

# 

# The training script can be used to train the CNN model using the required dataset and generate the trained model file.

# 

# ```bash

# python train\_model.py

# ```

# 

# > Training a deep learning model may require significant processing time and system resources.

# 

# \## Data Files

# 

# \### `doctors.json`

# 

# Contains doctor-related information used by the application.

# 

# \### `products.json`

# 

# Contains product information used for displaying recommendations/information within the application.

# 

# \### `HAM10000\_metadata.csv`

# 

# Contains metadata associated with the HAM10000 dataset.

# 

# \### `ISIC2018\_Task3\_Test\_GroundTruth.csv`

# 

# Contains ground-truth information used during the project's data-processing and model-development workflow.

# 

# \## Important Note About Recommendations

# 

# The product information displayed by this project is based on the application's predefined data.

# 

# The system should \*\*not be treated as a medical recommendation engine or diagnostic tool\*\*. Product suitability can vary between individuals, and medical conditions should be evaluated by qualified healthcare professionals.

# 

# \## Limitations

# 

# \* The trained model is not included because of GitHub's file-size restrictions.

# \* The complete image dataset is not included in the repository.

# \* Model predictions may not be accurate for every image or user.

# \* Image quality and lighting can affect predictions.

# \* The application is intended for educational purposes.

# \* Product information is based on predefined application data.

# \* The system does not replace professional medical diagnosis.

# 

# \## Future Improvements

# 

# \* Improve model accuracy through additional training and validation.

# \* Add model performance metrics such as accuracy, precision, recall, and F1-score.

# \* Add confidence scores for predictions.

# \* Improve image preprocessing and validation.

# \* Add a database for product and doctor information.

# \* Add user authentication.

# \* Improve recommendation personalization.

# \* Deploy the application to a cloud platform.

# \* Improve mobile responsiveness and user interface design.

# \* Add proper model versioning and deployment management.

# 

# \## Screenshots

# 

# Screenshots of the application can be added here to demonstrate the user interface and prediction workflow.

# 

# \### Home Page

# 

# \*Add screenshot here.\*

# 

# \### Prediction Result

# 

# \*Add screenshot here.\*

# 

# \### Product Recommendation

# 

# \*Add screenshot here.\*

# 

# \## Acknowledgements

# 

# This project uses the \*\*HAM10000 dataset\*\* for skin-lesion image classification.

# 

# The dataset should be properly acknowledged and cited according to its original publication and dataset terms when the project is used or redistributed.

# 

# \## Author

# 

# \*\*Syam\*\*

# Integrated M.Tech – Computer Science

# VIT University

# 

# \## Disclaimer

# 

# This project is developed for \*\*educational and demonstration purposes\*\*.

# 

# The predictions generated by the application are not a substitute for professional medical diagnosis, treatment, or medical advice. Users should consult a qualified healthcare professional regarding any skin condition or health concern.

# 

# \## License

# 

# This project is provided for educational purposes. Please refer to the repository's `LICENSE` file for the applicable license terms.



