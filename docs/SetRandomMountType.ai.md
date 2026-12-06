+++
title = "SetRandomMountType"
api_version = "101051"
category = "General"
+++

# SetRandomMountType

Sets the random mount type to disable random mount selection when a mount is used.

## Signature

```lua
SetRandomMountType([RandomMountType|#RandomMountType] randomMountType, [GameplayActorCategory|#GameplayActorCategory] actorCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| randomMountType | RandomMountType | The type of random mount to set. |
| actorCategory | GameplayActorCategory | The category of the actor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetRandomMountType(RANDOM_MOUNT_TYPE_NONE, ACTOR_CATEGORY_CHARACTER)
