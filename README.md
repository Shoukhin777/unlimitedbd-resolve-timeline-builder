# UnlimitedBD Resolve Timeline Builder

Created and owned by Shoukhin.

Build a deterministic Resolve edit decision list from explicit media IDs and append bounded source frame ranges into a new scratch timeline.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

The CLI prints a portable frame-accurate edit plan. To apply it, a trusted local Python script imports core.apply, obtains the installed Resolve scripting object, and supplies a dictionary of verified MediaPoolItem bindings. Use a new scratch timeline in a dedicated project. The adapter refuses mismatched frame rates or duplicate timeline names. Verify returned timeline durations independently; API success does not guarantee all source frame conventions.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Ordered source media IDs, inclusive start/end frames and frame rate; optional existing Media Pool objects supplied by a trusted caller.

Output: Exact planned durations, record offsets, and optional new Resolve timeline with clip append results.

Limitations: Library adapter requires a trusted caller to map media IDs to actual Resolve MediaPoolItem objects. Explicit new timeline only, exact current project name and no duplicate timeline name. Does not add transitions, retime, delete, or alter existing timelines. Partial failures may leave a new incomplete timeline for inspection. No production editing in tests.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#DavinciResolve #Timeline #Editing #Edl #Automation #Python #OpenSource #UnlimitedbdLabs

## License

MIT. See LICENSE.
