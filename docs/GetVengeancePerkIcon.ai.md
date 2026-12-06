+++
title = "GetVengeancePerkIcon"
api_version = "101051"
category = "General"
+++

# GetVengeancePerkIcon

Returns the icon texture for a vengeance perk definition ID.

## Signature

```lua
GetVengeancePerkIcon(*integer* _defId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| defId | integer | The definition ID of the vengeance perk. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture for the vengeance perk. |

## Example

```lua
local icon = GetVengeancePerkIcon(perkId)
