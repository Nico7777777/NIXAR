from datasets import load_dataset

script_subset_name = [
	# Logographic writing system ~ vokens most suitable
	"cmn_Hani",
	"jpn_Jpan",
	# Alphabetic writing system ~ tokens most suitable
	"spa_Latn",
	"fra_Latn",
	"ron_Latn",
	# Abugida - fucking no clue
	"tam_Taml"
]
dataset = load_dataset("HuggingfaceFW/fineweb-2", name="cmn_Hani", split="train", streaming=True)

for row in dataset:
	text = row["text"]
	print(text)
	break
