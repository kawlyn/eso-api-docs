+++
title = "GetRandomMountType"
api_version = "101051"
category = "General"
+++

# GetRandomMountType

Returns a random mount type for the specified actor category, or `RANDOM_MOUNT_TYPE_NONE` if no mount type is found.

## Signature

```lua
GetRandomMountType(actorCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | GameplayActorCategory | The actor category to check for random mount types. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| randomMountType | RandomMountType | A random mount type associated with the category, or `RANDOM_MOUNT_TYPE_NONE`. |

## Example

```lua
local mountType = GetRandomMountType(actorCategory)
if mountType ~= RANDOM_MOUNT_TYPE_NONE then
    -- Mount type found
end
