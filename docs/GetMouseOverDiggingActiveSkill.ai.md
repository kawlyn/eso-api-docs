+++
title = "GetMouseOverDiggingActiveSkill"
api_version = "101051"
category = "General"
+++

# GetMouseOverDiggingActiveSkill

Returns the digging active skill currently under the mouse cursor.

## Signature

```lua
GetMouseOverDiggingActiveSkill()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| diggingActiveSkill | DiggingActiveSkills | The digging active skill currently under the mouse cursor, or nil if none. |

## Example

```lua
local mouseOverSkill = GetMouseOverDiggingActiveSkill()
if mouseOverSkill then
    SetSelectedDiggingActiveSkill(mouseOverSkill)
end
