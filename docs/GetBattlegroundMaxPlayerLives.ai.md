+++
title = "GetBattlegroundMaxPlayerLives"
api_version = "101051"
category = "General"
+++

# GetBattlegroundMaxPlayerLives

Returns the maximum number of lives a player can have in a specific battleground.

## Signature

```lua
GetBattlegroundMaxPlayerLives(*integer* _battlegroundId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxPlayerLives | integer | The maximum number of lives a player can have in the specified battleground. |

## Example

```lua
local currentBattlegroundId = GetCurrentBattlegroundId()
for lifeIconNumber = 1, GetBattlegroundMaxPlayerLives(currentBattlegroundId) do
    -- Logic to create life icons
end
