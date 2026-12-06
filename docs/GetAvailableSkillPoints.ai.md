+++
title = "GetAvailableSkillPoints"
api_version = "101051"
category = "General"
+++

# GetAvailableSkillPoints

Returns the number of skill points the player currently has available to spend.

## Signature

```lua
GetAvailableSkillPoints()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPoints | integer | The number of available skill points. |

## Example

```lua
if GetAvailableSkillPoints() > 0 then
    print("You have skill points available.")
end
