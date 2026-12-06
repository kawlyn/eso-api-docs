+++
title = "GetItemLinkActorCategory"
api_version = "101051"
category = "General"
+++

# GetItemLinkActorCategory

Returns the actor category of the specified item link.

## Signature

```lua
GetItemLinkActorCategory(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actorCategory | GameplayActorCategory | The actor category of the item link. |

## Example

```lua
local itemLink = "someItemLinkString"
local category = GetItemLinkActorCategory(itemLink)
if category == GAMEPLAY_ACTOR_CATEGORY_COMPANION then
    -- Handle companion logic
end
