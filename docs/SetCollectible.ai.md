+++
title = "SetCollectible"
api_version = "101051"
category = "Collectibles"
+++

# SetCollectible

Sets collectible information on a tooltip, including its nickname, purchasable status, and block reasons.

## Signature

```lua
SetCollectible(*integer* _collectibleId_, *bool* _addNickname_, *bool* _showPurchasableHint_, *bool* _showBlockReason_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| addNickname | bool | Whether to display the collectible's nickname. |
| showPurchasableHint | bool | Whether to display a hint if the collectible is purchasable. |
| showBlockReason | bool | Whether to display a reason if the collectible is blocked. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local SHOW_NICKNAME = true
local SHOW_PURCHASABLE_HINT = true
local SHOW_BLOCK_REASON = true
ItemTooltip:SetCollectible(12345, SHOW_NICKNAME, SHOW_PURCHASABLE_HINT, SHOW_BLOCK_REASON, ACTOR_CATEGORY_PLAYER)
