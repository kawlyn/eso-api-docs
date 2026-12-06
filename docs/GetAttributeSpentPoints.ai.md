+++
title = "GetAttributeSpentPoints"
api_version = "101051"
category = "General"
+++

# GetAttributeSpentPoints

Returns the number of attribute points spent for a specific attribute type.

## Signature

```lua
GetAttributeSpentPoints(*integer* _attributeType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| attributeType | integer | The type of attribute to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| points | integer | The number of attribute points spent. |

## Example

```lua
local magickaPoints = GetAttributeSpentPoints(ATTRIBUTE_MAGICKA)
