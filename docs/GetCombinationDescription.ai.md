+++
title = "GetCombinationDescription"
api_version = "101051"
category = "General"
+++

# GetCombinationDescription

Retrieves the description string for a combination fragment collectible based on the provided ID.

## Signature

```lua
GetCombinationDescription(*integer* _combinationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The ID of the combination fragment. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationDescription | string | The description string for the combination. |

## Example

```lua
local combinationId = 12345
local combinationDescription = GetCombinationDescription(combinationId)
if combinationDescription ~= "" then
    print(combinationDescription)
end
