import langextract as lx
import textwrap, json, asyncio, aiofiles
from time import time
from infoXtract.read_file import read_file
from infoXtract.get_examples import get_examples
from config import Config

config = Config()

with open(f"{config.data_dir}/{config.descriptions_file}", "r") as f:
    descriptions = json.load(f)

values_to_extract = ""
for key, values in descriptions.items():
    if values:
        values_to_extract += f" -> {key}:\n" + "".join(f"\t - {v}\n" for v in values) + "\n"
    else:
        values_to_extract += f" -> {key}\n\n"

prompt = textwrap.dedent(f"""
You are an expert in extracting values from text.
Extract the following values from the text:

{values_to_extract}

Return the exact value that matches the description.
Do not paraphrase or summarize the value.
If the value is not found, return "No value found".
""")

examples = get_examples()

async def extract_values(paper_name: str):
    pages = await read_file(f"{config.paper_dir}/{paper_name}.pdf")
    text = "\n".join(p.page_content for p in pages)

    start_time = time()

    # Offload ONLY the synchronous lx.extract to a worker thread
    result = await asyncio.to_thread(
        lx.extract,
        text_or_documents=text,                          # text_or_documents
        prompt_description=prompt,                        # prompt_description
        examples=examples,                      # examples
        extraction_passes=config.extraction_passes,      # extraction_passes
        batch_length=config.batch_length,           # batch_length
        max_workers=config.max_workers,            # max_workers
        max_char_buffer=config.max_char_buffer,        # max_char_buffer
        temperature=0.0,                           # temperature
        model_id=config.model_id,                # model_id
        api_key=config.api_key,                # api_key
        fence_output=True,                          # fence_output
        use_schema_constraints=False                          # use_schema_constraints
    )

    print(f"Time taken: {time() - start_time:.2f} seconds")
    print(f"Extracted {len(result.extractions)} entities from {len(result.text):,} characters")

    # These appear to be async in your original code — await them directly
    await lx.io.save_annotated_documents(
        [result],
        output_name=f"{paper_name[:50]}_extractions.jsonl",
        output_dir=f"{config.output_dir}"
    )

    html_content = lx.visualize(f"{config.output_dir}/{paper_name[:50]}_extractions.jsonl")

    async with aiofiles.open(
        f"{config.visualization_dir}/{paper_name[:50]}_visualization.html", "w", encoding="utf-8"
    ) as f:
        await f.write(getattr(html_content, "data", html_content))

    print(f"Interactive visualization saved to {config.visualization_dir}/{paper_name[:50]}_visualization.html")
