+++
title = "IsItemLinkForcedNotDeconstructable"
api_version = "101051"
category = "General"
+++

# IsItemLinkForcedNotDeconstructable

Checks if an item link is forced not deconstructable.

## Signature

```lua
IsItemLinkForcedNotDeconstructable(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemNotDeconstructable | bool | True if the item link is forced not deconstructable, false otherwise. |

## Example

```lua
if IsItemLinkForcedNotDeconstructable(itemLink) then
    -- Handle forced not deconstructable item
end
