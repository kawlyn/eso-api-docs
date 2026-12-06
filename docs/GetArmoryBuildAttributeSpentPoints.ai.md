+++
title = "GetArmoryBuildAttributeSpentPoints"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildAttributeSpentPoints

Returns the number of attribute points spent on a specific attribute for a given armory build index.

## Signature

```lua
GetArmoryBuildAttributeSpentPoints(luaindex buildIndex, [Attributes|#Attributes] attributeType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |
| attributeType | [Attributes|#Attributes] | The attribute type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| spentPoints | integer | The total number of attribute points spent. |

## Example

```lua
local points = GetArmoryBuildAttributeSpentPoints(buildIndex, ATTRIBUTE_MAGICKA)
