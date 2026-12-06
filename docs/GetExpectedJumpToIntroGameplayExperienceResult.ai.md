+++
title = "GetExpectedJumpToIntroGameplayExperienceResult"
api_version = "101051"
category = "Group & Instance"
+++

# GetExpectedJumpToIntroGameplayExperienceResult

Returns a result indicating whether the player is eligible to jump to intro gameplay.

## Signature

```lua
GetExpectedJumpToIntroGameplayExperienceResult()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| expectedResult | IntroGameplayExperienceJumpResult | The result of the expected jump to intro gameplay experience. |

## Example

```lua
if GetExpectedJumpToIntroGameplayExperienceResult() == INTRO_GAMEPLAY_EXPERIENCE_JUMP_RESULT_SUCCESS then
    -- Logic to jump to intro gameplay
end
