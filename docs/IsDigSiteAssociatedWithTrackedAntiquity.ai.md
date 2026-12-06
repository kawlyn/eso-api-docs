+++
title = "IsDigSiteAssociatedWithTrackedAntiquity"
api_version = "101051"
category = "General"
+++

# IsDigSiteAssociatedWithTrackedAntiquity

Checks whether a specific dig site is associated with the currently tracked antiquity.

## Signature

```lua
IsDigSiteAssociatedWithTrackedAntiquity(*integer* _digSiteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| digSiteId | integer | The ID of the dig site to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAssociated | bool | True if the dig site is associated with the tracked antiquity, false otherwise. |

## Example

```lua
local digSiteId = 12345
if IsDigSiteAssociatedWithTrackedAntiquity(digSiteId) then
    -- Logic for associated dig site
end
