+++
title = "GetTributeCardRarity"
api_version = "101051"
category = "General"
+++

# GetTributeCardRarity

Returns the rarity of a tribute card based on its definition ID.

## Signature

```lua
GetTributeCardRarity(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemRarity | ItemDisplayQuality | The rarity of the tribute card. |

## Example

```lua
local rarity = GetTributeCardRarity(cardDefId)
