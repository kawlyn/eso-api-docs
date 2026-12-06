+++
title = "GetNumGuildPermissionRequisites"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildPermissionRequisites

Returns the number of prerequisites required for a specific guild permission.

## Signature

```lua
GetNumGuildPermissionRequisites(permission)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| permission | [GuildPermission|#GuildPermission] | The specific guild permission to check for prerequisites. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDependencies | integer | The number of prerequisites required for the specified permission. |

## Example

```lua
local count = GetNumGuildPermissionRequisites(GUILD_PERMISSION_PERMISSION_EDIT)
if count > 0 then
    print("This permission has prerequisites.")
end
