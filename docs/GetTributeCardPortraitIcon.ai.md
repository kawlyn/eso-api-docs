+++
title = "GetTributeCardPortraitIcon"
api_version = "101051"
category = "General"
+++

# GetTributeCardPortraitIcon

Returns the texture name of the portrait for a tribute card based on its definition ID.

## Signature

```lua
GetTributeCardPortraitIcon(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| portraitIcon | textureName | The texture name of the card's portrait. |

## Example

```lua
local portraitIcon = GetTributeCardPortraitIcon(cardDefId)
