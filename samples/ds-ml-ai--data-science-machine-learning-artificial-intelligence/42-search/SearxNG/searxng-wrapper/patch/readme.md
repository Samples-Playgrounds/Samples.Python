
site-packages/searxng_wrapper/client.py", line 61, in search number_of_results=results["number_of_results"], ~~~~~~~^^^^^^^^^^^^^^^^^^^^^ KeyError: 'number_of_results'


# Change this:
number_of_results=results["number_of_results"],

# To this:
number_of_results=results.get("number_of_results", len(results.get("results", []))),




sed \
    -i \
    's/results\["number_of_results"\]/results.get("number_of_results", len(results.get("results", [])))/' \
    /path/to/site-packages/searxng_wrapper/client.py



Auto-locate the file in your active Python environment

If you want Python to find the exact path in site-packages and patch it automatically:

sed \
    -i \
    's/results\["number_of_results"\]/results.get("number_of_results", len(results.get("results", [])))/' \
    $(python -c "import searxng_wrapper.client as c; print(c.__file__)")



Verify the change

Check line 61 to confirm the patch applied cleanly:

sed \
    -n '58,64p' \
    $(python -c "import searxng_wrapper.client as c; print(c.__file__)")
