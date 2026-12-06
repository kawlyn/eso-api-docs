+++
title = "GetItemLinkDyeStampId"
api_version = "101051"
category = "General"
+++

# GetItemLinkDyeStampId

Retrieves the ID of the dye stamp from an item link.

## Signature

```lua
GetItemLinkDyeStampId(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeStampId | integer | The ID of the dye stamp. |

## Example

```lua
local dyeStampId = GetItemLinkDyeStampId(itemLink)
