+++
title = "GetDigToolUIKeybindPosition"
api_version = "101051"
category = "General"
+++

# GetDigToolUIKeybindPosition

Returns the screen coordinates for the UI keybind associated with the specified digging active skill.

## Signature

```lua
GetDigToolUIKeybindPosition([DiggingActiveSkills|#DiggingActiveSkills] diggingActiveSkill)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| diggingActiveSkill | [DiggingActiveSkills|#DiggingActiveSkills] | The digging active skill to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | The horizontal screen coordinate. |
| y | number | The vertical screen coordinate. |

## Example

```lua
local x, y = GetDigToolUIKeybindPosition(skill)
