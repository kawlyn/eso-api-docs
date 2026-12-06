+++
title = "SendOutfitChangeRequest"
api_version = "101051"
category = "General"
+++

# SendOutfitChangeRequest

Sends a request to change an outfit, including dye and material details.

## Signature

```lua
SendOutfitChangeRequest(*bool* _useFlatCurrency_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_, *luaindex* _outfitIndex_, *[OutfitSlot|#OutfitSlot]* _outfitSlot_, *integer* _collectibleId_, *luaindex* _itemMaterialIndex_, *integer* _primaryDyeId_, *integer* _secondaryDyeId_, *integer* _accentDyeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| useFlatCurrency | bool | Indicates whether to use flat currency. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | None |
| outfitIndex | luaindex | None |
| outfitSlot | [OutfitSlot|#OutfitSlot] | None |
| collectibleId | integer | None |
| itemMaterialIndex | luaindex | None |
| primaryDyeId | integer | None |
| secondaryDyeId | integer | None |
| accentDyeId | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local useFlatCurrency = true
outfitManipulator:SendOutfitChangeRequest(useFlatCurrency)
