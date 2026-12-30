# Design reference

Attach this to your second prompt.

- Four classes only: Crop, SeedTray, Bed, Plan.
- Prefer composition: a Plan has Beds, a Bed has Crops, a SeedTray has Crops.
- No inheritance unless you can name two real subclasses today.
- No databases, no notifications, no user accounts.
- Every rule from the request lives in exactly one class.
- Output Mermaid `classDiagram` code.
