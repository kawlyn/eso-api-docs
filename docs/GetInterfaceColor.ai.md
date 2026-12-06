+++
title = "GetInterfaceColor"
api_version = "101051"
category = "General"
+++

# GetInterfaceColor

Returns the RGBA color values for a specific interface color type and field value.

## Signature

```lua
GetInterfaceColor(*[InterfaceColorType|#InterfaceColorType]* _interfaceColorType_, *integer* _fieldValue_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| interfaceColorType | InterfaceColorType | The type of interface color to retrieve. |
| fieldValue | integer | The specific field value within the color type to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| red | number | The red component of the color. |
| green | number | The green component of the color. |
| blue | number | The blue component of the color. |
| alpha | number | The alpha component of the color. |

## Example

```lua
local sellColor = GetInterfaceColor(INTERFACE_COLOR_TYPE_ITEM_TOOLTIP, ITEM_TOOLTIP_COLOR_SELLS_FOR)
