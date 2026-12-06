+++
title = "ChallengeTargetToTribute"
api_version = "101051"
category = "General"
+++

# ChallengeTargetToTribute

Initiates a tribute challenge against a specific character.

## Signature

```lua
ChallengeTargetToTribute(string characterOrDisplayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The name of the character to challenge to a tribute event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function TributeInviteOption()
    ChallengeTargetToTribute(characterName)
end
