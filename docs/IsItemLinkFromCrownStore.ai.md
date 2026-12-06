+++
title = "IsItemLinkFromCrownStore"
api_version = "101051"
category = "General"
+++

# IsItemLinkFromCrownStore

Checks if the provided item link originates from the Crown Store.

## Signature

```lua
IsItemLinkFromCrownStore(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFromCrownStore | bool | True if the item link is from the Crown Store, otherwise false. |

## Example

```lua
local isCrownStoreItem = IsItemLinkFromCrownStore(itemLink)
if isCrownStoreItem then
    print("Item is from Crown Store")
end
