+++
title = "CheckGuildKeepClaim"
api_version = "101051"
category = "Guilds"
+++

# CheckGuildKeepClaim

Checks if a specific guild can claim a specific keep and returns the result type.

## Signature

```lua
CheckGuildKeepClaim(*integer* _guildId_, *integer* _keepId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |
| keepId | integer | The ID of the keep to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer | The result of the claim check. |

## Example

```lua
local result = CheckGuildKeepClaim(12345, 67890)
if result == CLAIM_KEEP_RESULT_TYPE_SUCCESS then
    -- Claim is available
end
