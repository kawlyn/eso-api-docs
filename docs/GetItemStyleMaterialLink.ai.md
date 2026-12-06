+++
title = "GetItemStyleMaterialLink"
api_version = "101051"
category = "General"
+++

# GetItemStyleMaterialLink

Returns a link string for the material used by the specified item style.

## Signature

```lua
*GetItemStyleMaterialLink(*integer* _itemStyleId_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer | The ID of the item style. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The link string for the item style material. |

## Example

```lua
local styleItemLink = GetItemStyleMaterialLink(validItemStyleId)
