+++
title = "GetCollectibleNickname"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleNickname

Retrieves the nickname associated with the specified collectible ID.

## Signature

```lua
GetCollectibleNickname(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The nickname of the collectible, or an empty string if no nickname is set. |

## Example

```lua
local collectibleId = 12345
local nickname = GetCollectibleNickname(collectibleId)
if nickname ~= "" then
    print("Nickname: " .. nickname)
end
