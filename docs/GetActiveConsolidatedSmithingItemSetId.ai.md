+++
title = "GetActiveConsolidatedSmithingItemSetId"
api_version = "101051"
category = "General"
+++

# GetActiveConsolidatedSmithingItemSetId

Returns the ID of the currently active item set for consolidated smithing.

## Signature

```lua
GetActiveConsolidatedSmithingItemSetId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the active item set. |

## Example

```lua
local activeSetId = GetActiveConsolidatedSmithingItemSetId()
if activeSetId ~= 0 then
    print("Active Set ID: " .. activeSetId)
end
