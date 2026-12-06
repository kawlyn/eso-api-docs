+++
title = "GetCollectibleRestrictionsByType"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleRestrictionsByType

Returns information about restrictions applied to a specific collectible, including whether restrictions exist, if they are passed, and the names of allowed actors.

## Signature

```lua
GetCollectibleRestrictionsByType(*integer* _collectibleId_, *[CollectibleRestrictionType|#CollectibleRestrictionType]* _restrictionType_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |
| restrictionType | [CollectibleRestrictionType|#CollectibleRestrictionType] | The type of restriction to check. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRestrictions | bool | True if restrictions exist for the specified parameters. |
| passesRestrictions | bool | True if the restrictions are passed. |
| allowedNamesString | string | A string containing the names of allowed actors. |

## Example

```lua
local hasRestrictions, passesRestrictions, allowedNamesString = GetCollectibleRestrictionsByType(collectibleId, restrictionType, actorCategory)
