+++
title = "GetWornBagForGameplayActorCategory"
api_version = "101051"
category = "General"
+++

# GetWornBagForGameplayActorCategory

Returns the bag ID containing the currently worn items for a specific actor category.

## Signature

```lua
GetWornBagForGameplayActorCategory([GameplayActorCategory|#GameplayActorCategory] actorCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor (e.g., player, companion). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the currently worn items for the specified actor category. |

## Example

```lua
local actorCategory = GetItemLinkActorCategory(itemLink)
local wornBag = GetWornBagForGameplayActorCategory(actorCategory)
