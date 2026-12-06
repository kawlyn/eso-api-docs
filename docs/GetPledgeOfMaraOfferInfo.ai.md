+++
title = "GetPledgeOfMaraOfferInfo"
api_version = "101051"
category = "General"
+++

# GetPledgeOfMaraOfferInfo

Returns information about a Pledge of Mara offer, including the target character name, the time since the request, whether the current player is the sender, and the target's display name.

## Signature

```lua
GetPledgeOfMaraOfferInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetCharacterName | string | The name of the character receiving the offer. |
| millisecondsSinceRequest | integer | The time elapsed since the offer was sent. |
| isSender | bool | A boolean indicating if the current player is the sender. |
| targetDisplayName | string | The display name of the target character. |

## Example

```lua
local targetCharacterName, aMillisecondsSinceRequest, isSender, targetDisplayName = GetPledgeOfMaraOfferInfo()
if(targetCharacterName ~= "") then
    -- Handle offer logic
end
