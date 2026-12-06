+++
title = "IsDiggingActiveSkillUnlocked"
api_version = "101051"
category = "General"
+++

# IsDiggingActiveSkillUnlocked

Checks whether the player has unlocked the specified digging active skill.

## Signature

```lua
IsDiggingActiveSkillUnlocked(*[DiggingActiveSkills|#DiggingActiveSkills]* _diggingActiveSkill_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| diggingActiveSkill | DiggingActiveSkills | The digging active skill to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnlocked | bool | True if the skill is unlocked, false otherwise. |

## Example

```lua
if IsDiggingActiveSkillUnlocked(skill) then
    print("Skill is unlocked.")
end
