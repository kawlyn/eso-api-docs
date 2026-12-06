+++
title = "GetItemSetClassRestrictions"
api_version = "101051"
category = "General"
+++

# GetItemSetClassRestrictions

Retrieves class restriction information for a specific item set, including whether restrictions exist, if the current character passes them, and the list of allowed class names.

## Signature

```lua
GetItemSetClassRestrictions(itemSetId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The ID of the item set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRestrictions | bool | True if the item set has class restrictions. |
| passesRestrictions | bool | True if the current character passes the item set's class restrictions. |
| allowedNamesString | string | A string containing the names of the classes allowed to use the item set. |

## Example

```lua
local hasRestrictions, passesRestrictions, allowedNamesString = GetItemSetClassRestrictions(itemSetId)
if hasRestrictions then
    -- Logic to display restrictions
end
