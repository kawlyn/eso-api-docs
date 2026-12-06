+++
title = "RequestSetPerkSelectionForRoleByIndex"
api_version = "101051"
category = "General"
+++

# RequestSetPerkSelectionForRoleByIndex

Requests to set the perk selection for a role based on the provided indices.

## Signature

```lua
RequestSetPerkSelectionForRoleByIndex(luaindex redPerkIndex, luaindex yellowPerkIndex, luaindex bluePerkIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| redPerkIndex | luaindex |  |
| yellowPerkIndex | luaindex |  |
| bluePerkIndex | luaindex |  |
| roleIndex | luaindex:nilable |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [VengeanceActionResult|#VengeanceActionResult] |  |

## Example

```lua
local redIndex = 1
local yellowIndex = 2
local blueIndex = 3
local result = RequestSetPerkSelectionForRoleByIndex(redIndex, yellowIndex, blueIndex)
if result == VENGEANCE_ACTION_RESULT_SUCCESS then
    -- Handle success
end
