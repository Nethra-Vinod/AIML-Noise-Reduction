import soundata

# 1. Initialize the dataset
dataset = soundata.initialize(
    'urbansound8k',
    data_home='datasets'   # folder where data will be stored
)

# 2. Download the dataset (only first time!)
dataset.download()

# 3. Validate dataset
dataset.validate()

print("UrbanSound8K is ready!")
