+++
title = "GetAttributeDerivedStatPerPointValue"
api_version = "101051"
category = "General"
+++

# GetAttributeDerivedStatPerPointValue

Returns the value of a derived stat gained per point of a specific attribute.

## Signature

```lua
GetAttributeDerivedStatPerPointValue(*integer* _attribute_, *integer* _stat_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| attribute | integer | The attribute type to query. |
| stat | integer | The stat type associated with the attribute. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| amountPerPoint | number | The value of the derived stat gained per point of the attribute. |

## Example

```lua
local perPoint = GetAttributeDerivedStatPerPointValue(attributeType, STAT_TYPES[attributeType])
