+++
title = "SetSkillAbility"
api_version = "101051"
category = "General"
+++

# SetSkillAbility

Sets the specified ability within a skill line, optionally selecting the bad morph variant.

## Signature

```lua
SetSkillAbility(*integer* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_, *bool* _badMorph_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | integer | The type of skill (e.g., Weapon, Crafting, Ultimate). |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the specific ability within the skill line. |
| badMorph | bool | Whether to select the bad morph variant of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
