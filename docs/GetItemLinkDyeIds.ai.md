+++
title = "GetItemLinkDyeIds"
api_version = "101051"
category = "General"
+++

# GetItemLinkDyeIds

Returns the dye definition IDs for the primary, secondary, and accent dyes found in the item link.

## Signature

```lua
GetItemLinkDyeIds(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect for dye information. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryDefId | integer | The definition ID of the primary dye. |
| secondaryDefId | integer | The definition ID of the secondary dye. |
| accentDefId | integer | The definition ID of the accent dye. |

## Example

```lua
local primaryDefId, secondaryDefId, accentDefId = GetItemLinkDyeIds(itemLink)
