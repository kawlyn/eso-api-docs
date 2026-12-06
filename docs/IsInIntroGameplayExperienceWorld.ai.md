+++
title = "IsInIntroGameplayExperienceWorld"
api_version = "101051"
category = "General"
+++

# IsInIntroGameplayExperienceWorld

Checks whether the player is currently in the intro gameplay experience world.

## Signature

```lua
IsInIntroGameplayExperienceWorld()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
|  |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInIntroGameplayExperienceWorld | bool | Returns `true` if the player is in the intro gameplay experience world, otherwise `false`. |

## Example

```lua
if not IsInIntroGameplayExperienceWorld() then
    -- Logic to handle level up rewards
end
