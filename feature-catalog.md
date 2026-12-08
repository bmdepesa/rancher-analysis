# Rancher Manager — Feature Catalog

Feature inventory for the Rancher Manager server (`rancher/`, Go) and its UI (`dashboard/`, Vue). Features are grouped by category. For each one the catalog lists the backend and UI code locations and the e2e tests that exist today. Use it as the checklist for test coverage.

Paths are relative to `rancher/` (backend) and `dashboard/` (UI). Cypress specs are relative to `dashboard/cypress/e2e/tests/`. Backend test areas refer to `../test-analysis/tests-classification.md`. Relationship diagrams are in [`diagrams.md`](diagrams.md).

**93 features in 14 categories.** 24 are gated by one or more backend feature flags (28 distinct flags referenced).

## Coverage summary

| Coverage | Features |
|---|---|
| Backend e2e + UI e2e | 57 |
| Backend e2e only | 23 |
| UI e2e (Cypress) only | 7 |
| **No e2e found** | 6 |

![coverage by category](coverage-by-category.svg)

Coverage here means that an e2e test *exercises the area*. It does not mean all behaviour is asserted; see `../test-analysis/` for strength levels. Links from features to tests were made by hand and are a first pass, so verify before relying on a "covered" rating.

## Contents

- [Platform & Administration](#platform--administration) — 10 features
- [Authentication & Identity](#authentication--identity) — 13 features
- [Authorization & Access Control](#authorization--access-control) — 5 features
- [Multi-cluster Management](#multi-cluster-management) — 7 features
- [Cluster Provisioning](#cluster-provisioning) — 10 features
- [Cluster Day-2 Operations](#cluster-day-2-operations) — 6 features
- [Cluster Explorer & Kubernetes Resources](#cluster-explorer--kubernetes-resources) — 7 features
- [Projects, Namespaces & Quotas](#projects-namespaces--quotas) — 4 features
- [Apps, Charts & Extensions](#apps-charts--extensions) — 4 features
- [Continuous Delivery (Fleet)](#continuous-delivery-fleet) — 4 features
- [Observability & Security Add-ons](#observability--security-add-ons) — 8 features
- [APIs & Developer Interfaces](#apis--developer-interfaces) — 7 features
- [Prime & Enterprise](#prime--enterprise) — 4 features
- [Install, Upgrade & Distribution](#install-upgrade--distribution) — 4 features
- [Backend feature flags](#backend-feature-flags)
- [Gaps](#gaps-features-without-e2e-coverage)
- [Appendix: code not mapped to any feature](#appendix-code-not-mapped-to-any-feature)

## Platform & Administration

Server bootstrap, settings, feature flags, branding, global UI shell.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Global settings** (`settings`)<br>~186 server Settings (server-url, tls, ttl, registries, ui-*); edited via Global Settings. | `pkg/settings`<br>`pkg/controllers/dashboardapi/settings`<br>`pkg/controllers/management/settings`<br>`pkg/api/norman/customization/setting`<br>`pkg/api/norman/store/setting`<br>`pkg/api/steve/settings`<br>…+1 more | `shell/pages/c/_cluster/settings`<br>`shell/edit/management.cattle.io.setting`<br>`shell/list/management.cattle.io.setting.vue`<br>`shell/config/settings.ts`<br>`shell/config/product/settings.js` | `settings-features` (16 tests) | 4 specs<br>`pages/global-settings/index.spec.ts`<br>`pages/global-settings/performance.spec.ts`<br>`pages/global-settings/settings-p2.spec.ts`<br>`pages/global-settings/settings.spec.ts` | — |
| **Feature flags** (`feature-flags`)<br>33 backend feature flags (e.g. fleet, rke2, harvester, turtles, uiextension, aggregated-roletemplates) toggled in Global Settings. | `pkg/features`<br>`pkg/controllers/dashboardapi/feature`<br>`pkg/controllers/management/feature`<br>`pkg/api/norman/customization/feature`<br>`pkg/api/norman/store/feature` | `shell/list/management.cattle.io.feature.vue`<br>`shell/dialog/FeatureFlagListDialog.vue`<br>`shell/store/features.js`<br>`shell/config/features.js`<br>`shell/models/management.cattle.io.feature.js` | `settings-features` (16 tests) | 1 specs<br>`pages/global-settings/feature-flags.spec.ts` | — |
| **Server bootstrap & default data** (`bootstrap`)<br>First login/bootstrap password, default admin, default roles, node drivers, KDM seeding, migrations, CRD registration, TLS and cacerts. | `main.go`<br>`pkg/rancher`<br>`pkg/multiclustermanager`<br>`pkg/data`<br>`pkg/crds`<br>`pkg/tls`<br>…+7 more | `shell/pages/auth/setup.vue`<br>`shell/pages/auth/login.vue` | `release-infra` (10 tests) | 2 specs<br>`pages/generic/login.spec.ts`<br>`setup/rancher-setup.spec.ts` | — |
| **Branding, banners & custom links** (`branding-ui`)<br>UI brand (logo, colour), banners, custom home links, community links, favicon, CSP. | `pkg/ui` | `shell/pages/c/_cluster/settings/brand.vue`<br>`shell/pages/c/_cluster/settings/banners.vue`<br>`shell/pages/c/_cluster/settings/links.vue`<br>`shell/pages/c/_cluster/settings/DefaultLinksEditor.vue`<br>`shell/components/BrandImage.vue`<br>`shell/utils/brand.ts`<br>…+1 more | — | 5 specs<br>`pages/generic/favicons.spec.ts`<br>`pages/generic/links.spec.ts`<br>`pages/global-settings/banners.spec.ts`<br>`pages/global-settings/branding.spec.ts`<br>…+1 more | — |
| **Home page & cluster list landing** (`home`)<br>Landing page: cluster cards/list, pinning, links, release notes, landing-page preference. | `pkg/api/steve/clusters` | `shell/pages/home.vue`<br>`shell/pages/index.vue`<br>`shell/components/ClusterPinControl.vue`<br>`shell/components/LandingPagePreference.vue`<br>`shell/components/ReleaseWelcome`<br>`shell/utils/release-welcome.ts` | — | 5 specs<br>`pages/generic/home-links.spec.ts`<br>`pages/generic/home-list.spec.ts`<br>`pages/generic/home-settings.spec.ts`<br>`pages/generic/home.spec.ts`<br>…+1 more | — |
| **Navigation shell (top menu, side nav, namespace filter, preferences)** (`nav-shell`)<br>Cluster switcher, product side-nav, favourites, namespace filter, notification centre, user preferences, theme/locale, window manager. | `pkg/api/steve/userpreferences`<br>`pkg/api/steve/navlinks`<br>`pkg/api/norman/store/preference` | `shell/components/nav`<br>`shell/components/SideNav.vue`<br>`shell/pages/prefs.vue`<br>`shell/store/prefs.ts`<br>`shell/store/type-map.js`<br>`shell/config/product`<br>…+1 more | — | 9 specs<br>`accessibility/shell.spec.ts`<br>`navigation/page-actions.spec.ts`<br>`navigation/side-nav/main-side-menu.spec.ts`<br>`navigation/side-nav/nav-action-bar.spec.ts`<br>…+5 more | — |
| **About, version, diagnostics, licenses, 404** (`about-diag`)<br>About page (versions/CLI downloads), diagnostic bundle, licenses, error pages. | `pkg/version`<br>`pkg/buildconfig`<br>`pkg/api/steve/supportconfigs` | `shell/pages/about.vue`<br>`shell/pages/diagnostic.vue`<br>`shell/pages/licenses.vue`<br>`shell/pages/404.vue`<br>`shell/pages/fail-whale.vue`<br>`shell/dialog/DiagnosticTimingsDialog.vue` | — | 5 specs<br>`pages/generic/about.spec.ts`<br>`pages/generic/diagnostic.spec.ts`<br>`pages/generic/loading.spec.ts`<br>`pages/generic/not-found-page.spec.ts`<br>…+1 more | — |
| **Custom navigation links** (`navlinks`)<br>ui.cattle.io NavLink resources shown in the side nav. | `pkg/apis/ui.cattle.io`<br>`pkg/api/steve/navlinks` | `shell/pages/c/_cluster/navlinks`<br>`shell/edit/ui.cattle.io.navlink.vue`<br>`shell/list/ui.cattle.io.navlink.vue`<br>`shell/config/product/navlinks.js` | `rbac-globalroles` (145 tests) | — | — |
| **Session timeout / inactivity** (`inactivity`)<br>Idle logout driven by auth-user-session-* settings. | `pkg/auth/settings` | `shell/components/Inactivity.vue`<br>`shell/utils/inactivity.ts` | — | — | — |
| **Shared libraries (no user-facing feature)** (`shared-infra`)<br>Cross-cutting helper packages with no feature of their own: ref/resourcelink/k8slookup/utils/cert helpers and test mocks. Their behaviour is covered only through the features that call them. | `pkg/ref`<br>`pkg/resourcelink`<br>`pkg/k8slookup`<br>`pkg/utils`<br>`pkg/cert`<br>`pkg/auth/providers/authconfigtest`<br>…+2 more | — | — | — | — |

Depends on: `feature-flags` → `settings`; `branding-ui` → `settings`; `home` → `cluster-registry`; `inactivity` → `settings`, `login`

## Authentication & Identity

Login, external auth providers, tokens, users, SCIM, Rancher as OIDC provider.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Login / logout / first login** (`login`)<br>Local & external login flows, logout (incl. SLO), password change, bootstrap setup. | `pkg/auth/handler`<br>`pkg/auth/logout`<br>`pkg/auth/providers/local`<br>`pkg/auth/providers/publicapi`<br>`pkg/auth/providers/setup.go`<br>`pkg/auth/providers/providers.go`<br>…+5 more | `shell/pages/auth`<br>`shell/components/auth/login`<br>`shell/dialog/ChangePasswordDialog.vue`<br>`shell/dialog/SloDialog.vue`<br>`shell/store/auth.js`<br>`shell/utils/auth.js` | `auth-users` (92 tests)<br>`auth-providers` (197 tests) | 2 specs<br>`pages/generic/login.spec.ts`<br>`pages/user-menu/logout.spec.ts` | `v3-public` |
| **LDAP / Active Directory / OpenLDAP** (`authprov-ldap`)<br>LDAP-based providers with search, group membership, nested groups. | `pkg/auth/providers/activedirectory`<br>`pkg/auth/providers/ldap`<br>`pkg/auth/providers/common/ldap`<br>`pkg/agent/clean/adunmigration` | `shell/edit/auth/ldap` | `auth-providers` (197 tests) | 1 specs<br>`pages/users-and-auth/openldap.spec.ts` | — |
| **SAML providers (Okta, Keycloak, Ping, ADFS, Shibboleth, generic)** (`authprov-saml`)<br>SAML SSO with SLO and group claims. | `pkg/auth/providers/saml`<br>`pkg/controllers/managementapi/samlconfig` | `shell/edit/auth/saml.vue` | `auth-providers` (197 tests) | 2 specs<br>`pages/users-and-auth/genericsaml.spec.ts`<br>`pages/users-and-auth/okta.spec.ts` | — |
| **OIDC providers (Keycloak OIDC, generic OIDC, Cognito)** (`authprov-oidc`)<br>OIDC clients incl. Cognito & generic. | `pkg/auth/providers/oidc`<br>`pkg/auth/providers/keycloakoidc`<br>`pkg/auth/providers/genericoidc`<br>`pkg/auth/providers/cognito` | `shell/edit/auth/oidc.vue` | `auth-providers` (197 tests) | 1 specs<br>`pages/users-and-auth/cognito.spec.ts` | — |
| **OAuth providers (GitHub, GitHub App, Google, Azure AD)** (`authprov-oauth`)<br>GitHub (OAuth & App), Google OAuth, Azure AD (MS Graph). | `pkg/auth/providers/github`<br>`pkg/auth/providers/githubapp`<br>`pkg/auth/providers/googleoauth`<br>`pkg/auth/providers/azure`<br>`pkg/api/steve/github` | `shell/edit/auth/github.vue`<br>`shell/edit/auth/github-steps.vue`<br>`shell/edit/auth/github-app-steps.vue`<br>`shell/edit/auth/googleoauth.vue`<br>`shell/edit/auth/azuread.vue` | — | 2 specs<br>`pages/users-and-auth/azuread.spec.ts`<br>`pages/users-and-auth/githubapp.spec.ts` | — |
| **Auth provider configuration & lifecycle** (`authprov-config`)<br>AuthConfig CRs, enabling/disabling providers, allowed principals, access modes, hide local login, provider refresh. | `pkg/controllers/management/auth/auth_config.go`<br>`pkg/auth/providers/common`<br>`pkg/auth/providerrefresh`<br>`pkg/auth/principals`<br>`pkg/auth/cleanup`<br>`pkg/api/norman/customization/authn` | `shell/pages/c/_cluster/auth/config`<br>`shell/components/auth`<br>`shell/dialog/AddAuthProviderDialog.vue`<br>`shell/dialog/DisableAuthProviderDialog.vue`<br>`shell/dialog/DisableLastAuthProviderDialog.vue`<br>`shell/dialog/DisableLocalLoginDialog.vue`<br>…+3 more | `auth-providers` (197 tests) | 1 specs<br>`pages/users-and-auth/index.spec.ts` | `hide-local-auth-provider` |
| **Users & groups** (`users`)<br>User CRUD, activation, password reset, principals, group-principal role assignment, last login, user attributes. | `pkg/user`<br>`pkg/controllers/management/auth/user.go`<br>`pkg/controllers/management/auth/user_attribute_handler.go`<br>`pkg/controllers/management/auth/user_attribute_refresher.go`<br>`pkg/ext/stores/selfuser`<br>`pkg/ext/stores/groupmembershiprefreshrequest`<br>…+1 more | `shell/list/management.cattle.io.user.vue`<br>`shell/edit/management.cattle.io.user.vue`<br>`shell/detail/management.cattle.io.user.vue`<br>`shell/models/management.cattle.io.user.js`<br>`shell/list/group.principal.vue`<br>`shell/edit/group.principal.vue`<br>…+1 more | `auth-users` (92 tests) | 2 specs<br>`pages/users-and-auth/last-login-sort.spec.ts`<br>`pages/users-and-auth/users.spec.ts` | — |
| **User retention & activity** (`user-retention`)<br>Disable/delete inactive users, dry-run, retention cron, user activity tracking. | `pkg/auth/userretention`<br>`pkg/ext/stores/useractivity` | `shell/pages/c/_cluster/auth/user.retention`<br>`shell/components/user.retention` | `auth-users` (92 tests) | 1 specs<br>`pages/users-and-auth/user-retention.spec.ts` | — |
| **API tokens & kubeconfig tokens** (`tokens`)<br>v3 tokens, ext.cattle.io Token (ext tokens), TTLs, token hashing, account API keys. | `pkg/auth/tokens`<br>`pkg/ext/stores/tokens`<br>`pkg/controllers/management/auth/token.go`<br>`pkg/controllers/management/auth/exttoken.go`<br>`pkg/systemtokens`<br>`pkg/serviceaccounttoken` | `shell/pages/account`<br>`shell/edit/token.vue`<br>`shell/models/token.js` | `auth-tokens` (171 tests) | 1 specs<br>`pages/user-menu/account-api-keys.spec.ts` | `token-hashing` |
| **SCIM provisioning** (`scim`)<br>SCIM v2 users/groups endpoints driven by IdPs, with token and audit. | `pkg/auth/providers/scim`<br>`pkg/auth/scimconfig` | — | `auth-scim` (199 tests) | — | — |
| **Rancher as OIDC provider** (`rancher-oidc`)<br>OIDCClient resources and /oidc endpoints so apps can use Rancher as IdP. | `pkg/oidc`<br>`pkg/controllers/management/oidcprovider` | `shell/list/management.cattle.io.oidcclient.vue`<br>`shell/edit/management.cattle.io.oidcclient.vue`<br>`shell/detail/management.cattle.io.oidcclient.vue`<br>`shell/dialog/OidcClientSecretDialog.vue`<br>`shell/models/management.cattle.io.oidcclient.js` | `auth-oidc` (36 tests) | 2 specs<br>`pages/users-and-auth/oidcProvider.spec.ts`<br>`priority/oidc-provider-setup.spec.ts` | `oidc-provider` |
| **Kube-API authentication (ACE, token review, JWT auth)** (`ace-kubeapi-auth`)<br>Authorized Cluster Endpoint, TokenReview webhook, JWT authenticators. | `pkg/controllers/managementuser/clusterauthtoken`<br>`pkg/auth/requests`<br>`pkg/auth/webhook` | `shell/pages/c/_cluster/manager/jwt.authentication` | `auth-kubeapi` (28 tests) | 1 specs<br>`pages/manager/jwt-authentication.spec.ts` | — |
| **Audit logging** (`audit`)<br>AuditPolicy CRs, Rancher audit log writer, audit-log-username. | `pkg/auth/audit`<br>`pkg/controllers/auditlog`<br>`pkg/apis/auditlog.cattle.io` | `shell/list/auditlog.cattle.io.auditpolicy.vue`<br>`shell/edit/auditlog.cattle.io.auditpolicy`<br>`shell/detail/auditlog.cattle.io.auditpolicy.vue`<br>`shell/models/auditlog.cattle.io.auditpolicy.js` | `auth-scim` (199 tests) | — | `audit-log-username` |

Depends on: `login` → `settings`; `authprov-ldap` → `login`; `authprov-saml` → `login`; `authprov-oidc` → `login`; `authprov-oauth` → `login`; `authprov-config` → `login`; `users` → `login`; `user-retention` → `users`, `settings`; `tokens` → `login`; `scim` → `authprov-config`, `users`; `rancher-oidc` → `users`; `ace-kubeapi-auth` → `tokens`; `audit` → `users`

## Authorization & Access Control

Global/cluster/project roles, bindings, impersonation, PSA.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Global roles & bindings** (`global-roles`)<br>GlobalRole / GlobalRoleBinding (incl. inherited cluster roles & namespaced rules), restricted-admin, default roles. | `pkg/controllers/management/auth/globalroles`<br>`pkg/api/norman/customization/globalrole`<br>`pkg/api/norman/customization/globalrolebinding`<br>`pkg/api/norman/store/globalrole`<br>`pkg/api/norman/store/globalrolebindings`<br>`pkg/data/management/role_data.go`<br>…+3 more | `shell/pages/c/_cluster/auth/roles`<br>`shell/detail/management.cattle.io.globalrole.vue`<br>`shell/edit/management.cattle.io.globalrole.vue`<br>`shell/components/GlobalRoleBindings.vue`<br>`shell/models/management.cattle.io.globalrole.js`<br>`shell/models/management.cattle.io.globalrolebinding.js` | `rbac-globalroles` (145 tests) | 1 specs<br>`pages/users-and-auth/roles.spec.ts` | — |
| **Cluster / project role templates** (`role-templates`)<br>RoleTemplate lifecycle, inheritance, aggregation (aggregated-roletemplates), locked/default roles. | `pkg/controllers/management/auth/roletemplates`<br>`pkg/controllers/management/auth/role_template_lifecycle.go`<br>`pkg/controllers/management/auth/project_cluster`<br>`pkg/controllers/managementuser/rbac/roletemplates`<br>`pkg/controllers/managementuser/rbac/roletemplate_handler.go`<br>`pkg/api/norman/customization/roletemplate`<br>…+3 more | `shell/edit/management.cattle.io.roletemplate.vue`<br>`shell/detail/management.cattle.io.roletemplate.vue`<br>`shell/models/management.cattle.io.roletemplate.js`<br>`shell/components/auth/RoleDetailEdit.vue` | `rbac-roletemplates` (142 tests) | 1 specs<br>`pages/users-and-auth/role-templates-yaml.spec.ts` | `aggregated-roletemplates` |
| **Cluster & project membership (CRTB / PRTB)** (`members`)<br>Cluster/project role bindings, member management UI, service-account PRTB sync. | `pkg/controllers/management/auth/crtb_handler.go`<br>`pkg/controllers/management/auth/prtb_handler.go`<br>`pkg/controllers/management/auth/prtb_sa_controller.go`<br>`pkg/controllers/managementuser/rbac`<br>`pkg/api/norman/customization/roletemplatebinding`<br>`pkg/controllers/management/authprovisioningv2` | `shell/pages/c/_cluster/_product/members`<br>`shell/components/ExplorerMembers.vue`<br>`shell/components/RoleBindings.vue`<br>`shell/dialog/AddClusterMemberDialog.vue`<br>`shell/dialog/AddProjectMemberDialog.vue`<br>`shell/edit/management.cattle.io.clusterroletemplatebinding.vue`<br>…+2 more | `rbac-roletemplates` (142 tests)<br>`rbac-resources` (86 tests) | 1 specs<br>`pages/explorer2/cluster-project-members.spec.ts` | — |
| **Impersonation & user-context API access** (`impersonation`)<br>Impersonation service accounts, secrets cleanup, per-user access to downstream clusters. | `pkg/impersonation`<br>`pkg/controllers/managementuser/rbac/impersonation_handler.go` | — | `rbac-roletemplates` (142 tests) | — | `clean-stale-secrets` |
| **Pod Security Admission templates** (`psa`)<br>PSA configuration templates, project PSA labels, PSACT in clusters. | `pkg/apis/management.cattle.io/v3/pod_security_types.go`<br>`pkg/data/management/podadmissionconfigurationtemplate_data.go` | `shell/list/management.cattle.io.podsecurityadmissionconfigurationtemplate.vue`<br>`shell/edit/management.cattle.io.podsecurityadmissionconfigurationtemplate.vue`<br>`shell/components/PodSecurityAdmission.vue`<br>`shell/config/pod-security-admission.ts`<br>`shell/utils/pod-security-admission.ts` | `rbac-resources` (86 tests) | 2 specs<br>`pages/manager/pod-security-admissions.spec.ts`<br>`pages/manager/pod-security-policy-templates.spec.ts` | — |

Depends on: `global-roles` → `users`; `role-templates` → `global-roles`; `members` → `role-templates`, `projects`; `impersonation` → `members`; `psa` → `projects`

## Multi-cluster Management

Cluster registry, import, agents, tunnels and connectivity.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Cluster registry (management & provisioning clusters)** (`cluster-registry`)<br>management.cattle.io Cluster + provisioning.cattle.io Cluster objects, status, conditions, list/detail. | `pkg/cluster`<br>`pkg/clustermanager`<br>`pkg/controllers/management/cluster`<br>`pkg/controllers/management/clusterstatus`<br>`pkg/controllers/management/clusterstats`<br>`pkg/controllers/management/clusterconfigcopier`<br>…+11 more | `shell/pages/c/_cluster/manager`<br>`shell/list/management.cattle.io.cluster.vue`<br>`shell/list/provisioning.cattle.io.cluster.vue`<br>`shell/detail/provisioning.cattle.io.cluster.vue`<br>`shell/models/management.cattle.io.cluster.js`<br>`shell/models/provisioning.cattle.io.cluster.js`<br>…+2 more | `cluster-core` (19 tests)<br>`provisioning-core` (54 tests) | 5 specs<br>`pages/explorer/manager/index.spec.ts`<br>`pages/manager/cluster-list.spec.ts`<br>`pages/manager/cluster-manager.spec.ts`<br>`pages/manager/edit-fake-cluster.spec.ts`<br>…+1 more | — |
| **Import existing clusters** (`import`)<br>Generic import (registration command), imported RKE2/K3s with day-2 ops, version management. | `pkg/cluster/imported.go`<br>`pkg/cluster/imported_cluster_version_management.go`<br>`pkg/controllers/dashboard/clusterregistrationtoken`<br>`pkg/systemtemplate`<br>`pkg/controllers/capr/unmanaged`<br>`pkg/controllers/management/clusterdeploy` | `pkg/imported`<br>`shell/dialog/ImportDialog.vue`<br>`shell/edit/provisioning.cattle.io.cluster/CustomCommand.vue`<br>`shell/utils/cluster-registration.ts` | `provisioning-core` (54 tests)<br>`v2prov-imported` (38 tests) | 1 specs<br>`pages/manager/cluster-manager.spec.ts` | `imported-day-2-ops` |
| **Cluster agent, tunnels & agent upgrade** (`agents`)<br>cattle-cluster-agent / system-agent, tunnel server, agent TLS mode, agent customization, scheduling, PDB/priority classes, agent rollout. | `cmd/agent`<br>`pkg/agent`<br>`pkg/tunnelserver`<br>`pkg/dialer`<br>`pkg/peermanager`<br>`pkg/controllers/management/agentupgrade`<br>…+8 more | `shell/edit/provisioning.cattle.io.cluster/tabs/AgentConfiguration.vue`<br>`shell/edit/provisioning.cattle.io.cluster/AgentEnv.vue`<br>`shell/pages/c/_cluster/ecm` | `cluster-core` (19 tests) | 1 specs<br>`pages/manager/agent-configuration-rke2.spec.ts` | `cluster-agent-scheduling-customization`<br>`multi-cluster-management-agent` |
| **Cluster/k8s proxy, meta proxy & remotedialer proxy** (`cluster-proxy`)<br>/k8s/clusters/<id> proxy, /meta/proxy allow-list, remotedialer-proxy for extensions. | `pkg/clusterrouter`<br>`pkg/k8sproxy`<br>`pkg/httpproxy`<br>`pkg/controllers/managementapi/whitelistproxy`<br>`pkg/multiclustermanager/whitelist`<br>`pkg/api/steve/proxy` | `shell/plugins/dashboard-store/actions.js` | `auth-metaproxy` (33 tests)<br>`cluster-core` (19 tests) | — | — |
| **Nodes & machines (management view)** (`cluster-nodes`)<br>Node objects, drain/cordon, node sync, node annotations, machine lists/sets/deployments. | `pkg/controllers/management/node`<br>`pkg/controllers/managementuser/nodesyncer`<br>`pkg/node`<br>`pkg/api/norman/customization/node`<br>`pkg/api/norman/store/node`<br>`pkg/api/steve/machine`<br>…+2 more | `shell/list/node.vue`<br>`shell/detail/node.vue`<br>`shell/edit/node.vue`<br>`shell/edit/management.cattle.io.node.vue`<br>`shell/dialog/DrainNode.vue`<br>`shell/components/MgmtNodeList.vue`<br>…+5 more | `cluster-core` (19 tests)<br>`workloads` (52 tests) | 5 specs<br>`pages/explorer2/nodes/node-detail.spec.ts`<br>`pages/explorer2/nodes/node-list.spec.ts`<br>`pages/manager/machine-deployments.spec.ts`<br>`pages/manager/machine-sets.spec.ts`<br>…+1 more | — |
| **Cloud credentials** (`cloud-credentials`)<br>Credential secrets for AWS/Azure/GCP/DO/Linode/vSphere/Harvester/pnap/S3, validation & secret migration. | `pkg/controllers/management/cloudcredential`<br>`pkg/api/norman/customization/cred`<br>`pkg/controllers/management/secretmigrator`<br>`pkg/controllers/provisioningv2/secret` | `shell/cloud-credential`<br>`shell/pages/c/_cluster/manager/cloudCredential`<br>`shell/edit/cloudcredential.vue`<br>`shell/models/cloudcredential.js` | `provisioning-core` (54 tests) | 2 specs<br>`pages/manager/cloud-credential.spec.ts`<br>`pages/manager/cloud-credentials.spec.ts` | — |
| **Cluster registries & system default registry** (`registries`)<br>Private/global registries for system images & cluster registry configs (mirrors, auth), pull-secrets. | `pkg/cluster/private_registry.go`<br>`pkg/cluster/private_registry_docker_config.go`<br>`pkg/controllers/dashboard/privateregistry` | `shell/edit/provisioning.cattle.io.cluster/tabs/registries`<br>`shell/edit/management.cattle.io.setting/system-default-registry-pull-secrets.vue` | `provisioning-environments` (29 tests) | 1 specs<br>`pages/manager/registries.spec.ts` | — |

Depends on: `cluster-registry` → `login`; `import` → `cluster-registry`, `agents`; `agents` → `cluster-registry`; `cluster-proxy` → `agents`; `cluster-nodes` → `cluster-registry`; `cloud-credentials` → `login`; `registries` → `settings`, `cluster-registry`

## Cluster Provisioning

RKE2/K3s provisioning (node driver, custom), CAPI/Turtles, hosted K8s, Harvester.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **RKE2 / K3s provisioning engine (CAPR, planner)** (`prov-capr`)<br>Provisioning v2: planner, plan secrets, bootstrap, rkecontrolplane/rkecluster, system-agent plans, prebootstrap, machine lookup/drain. | `pkg/capr`<br>`pkg/plan`<br>`pkg/controllers/capr`<br>`pkg/controllers/provisioningv2`<br>`pkg/provisioningv2`<br>`pkg/rkecerts`<br>…+3 more | `shell/edit/provisioning.cattle.io.cluster/rke2.vue`<br>`shell/edit/provisioning.cattle.io.cluster/index.vue`<br>`shell/edit/provisioning.cattle.io.cluster/tabs`<br>`shell/core/types-provisioning.ts` | `provisioning-core` (54 tests)<br>`provisioning-environments` (29 tests)<br>`v2prov-provisioning` (23 tests) | 4 specs<br>`pages/manager/cilium-cni.spec.ts`<br>`pages/manager/cluster-provisioning-amazon-ec2-rke2.spec.ts`<br>`pages/manager/cluster-provisioning-azure-rke2.spec.ts`<br>`pages/manager/v2prov-capi.spec.ts` | `provisioningv2`<br>`rke2`<br>`provisioningprebootstrap` |
| **Node-driver (machine) provisioning** (`prov-nodedriver`)<br>Machine pools, machine configs (EC2, Azure, DO, Linode, vSphere, Harvester, pnap), machine provisioning, node/machine templates. | `pkg/controllers/capr/machineprovision`<br>`pkg/controllers/capr/dynamicschema`<br>`pkg/controllers/provisioningv2/machineconfigcleanup`<br>`pkg/controllers/provisioningv2/machinetemplatecleanup`<br>`pkg/controllers/managementuser/machinerole`<br>`pkg/controllers/managementuser/machineroletaint` | `shell/machine-config`<br>`shell/edit/provisioning.cattle.io.cluster/tabs/MachinePool.vue`<br>`shell/models/rke-machine.cattle.io.machinetemplate.js`<br>`shell/dialog/ScalePoolDownDialog.vue`<br>`shell/dialog/ScaleMachineDownDialog.vue` | `provisioning-core` (54 tests)<br>`v2prov-provisioning` (23 tests) | 2 specs<br>`pages/manager/cluster-provisioning-amazon-ec2-rke2.spec.ts`<br>`pages/manager/cluster-provisioning-azure-rke2.spec.ts` | — |
| **Custom cluster provisioning** (`prov-custom`)<br>Registering existing hosts with a join command (RKE2/K3s custom). | `pkg/controllers/capr/bootstraptoken`<br>`pkg/controllers/capr/bootstrap`<br>`pkg/controllers/dashboard/clusterregistrationtoken`<br>`pkg/capr/configserver`<br>`pkg/capr/installer` | `shell/edit/provisioning.cattle.io.cluster/CustomCommand.vue` | `provisioning-core` (54 tests)<br>`v2prov-provisioning` (23 tests) | 1 specs<br>`pages/manager/cluster-manager.spec.ts` | — |
| **Node drivers & kontainer drivers** (`node-drivers`)<br>Activate/deactivate node drivers (machine drivers) and kontainer drivers; driver metadata. | `pkg/controllers/management/drivers`<br>`pkg/controllers/nodedriver`<br>`pkg/controllers/managementapi/whitelistproxy/nodedriver`<br>`pkg/api/norman/customization/kontainerdriver`<br>`pkg/data/management/machinedriver_data.go`<br>`pkg/kontainerdriver`<br>…+1 more | `shell/pages/c/_cluster/manager/drivers`<br>`shell/edit/nodeDriver.vue`<br>`shell/edit/kontainerDriver.vue`<br>`shell/dialog/DeactivateDriverDialog.vue`<br>`shell/components/CreateDriver.vue`<br>`shell/models/nodedriver.js`<br>…+1 more | `provisioning-core` (54 tests) | 2 specs<br>`pages/manager/kontainer-drivers.spec.ts`<br>`pages/manager/node-drivers.spec.ts` | — |
| **Kubernetes version metadata (KDM) & channel server** (`kdm`)<br>Supported k8s versions, release channels, KDM refresh, deprecated/default versions. | `pkg/kontainerdrivermetadata`<br>`pkg/channelserver`<br>`pkg/data/management/kontainerdriver_data.go` | `shell/utils/kontainer.ts`<br>`shell/edit/provisioning.cattle.io.cluster/tabs/Basics.vue` | `kdm` (4 tests) | — | — |
| **Hosted Kubernetes (AKS / EKS / GKE / ACK)** (`prov-hosted`)<br>Create/import hosted clusters via operators; upstream refresh; operator chart management. | `pkg/controllers/management/aks`<br>`pkg/controllers/management/eks`<br>`pkg/controllers/management/gke`<br>`pkg/controllers/management/alibaba`<br>`pkg/controllers/management/clusterupstreamrefresher`<br>`pkg/controllers/dashboard/hostedcluster`<br>…+4 more | `pkg/aks`<br>`pkg/eks`<br>`pkg/gke`<br>`shell/pages/c/_cluster/manager/hostedprovider` | `provisioning-hosted` (12 tests) | 5 specs<br>`pages/manager/aks-cluster-provisioning.spec.ts`<br>`pages/manager/eks-cluster-provisioning.spec.ts`<br>`pages/manager/gke-cluster-provisioning.spec.ts`<br>`pages/manager/hosted-cluster-details.spec.ts`<br>…+1 more | — |
| **Harvester integration** (`harvester`)<br>Import Harvester, Harvester node driver / cloud provider, virtualization management UI. | `pkg/controllers/provisioningv2/harvestercleanup` | `pkg/harvester-manager`<br>`shell/config/harvester-manager-types.js`<br>`shell/cloud-credential/harvester.vue`<br>`shell/detail/harvesterhci.io.management.cluster.vue`<br>`shell/list/harvesterhci.io.management.cluster.vue` | `harvester` (4 tests) | 1 specs<br>`pages/virtualization-mgmt/harvester.spec.ts` | `harvester`<br>`harvester-baremetal-container-workload` |
| **Cluster API (Turtles) & CAPI clusters** (`turtles`)<br>Rancher Turtles installation and CAPI cluster display/management. | `pkg/controllers/dashboard/systemcharts`<br>`pkg/controllers/management/clusteroperator` | `shell/models/base-cluster.x-k8s.io.js`<br>`shell/models/cluster.x-k8s.io.machine.js` | `provisioning-core` (54 tests) | 1 specs<br>`pages/manager/v2prov-capi.spec.ts` | `turtles` |
| **Cluster templates & RKE1 / legacy** (`cluster-templates`)<br>Legacy RKE1 (kontainer-engine), compose, cluster templates, node templates/pools; behind the legacy flag. | `pkg/kontainer-engine`<br>`pkg/controllers/managementlegacy`<br>`pkg/controllers/managementuserlegacy`<br>`pkg/controllers/management/clusterprovisioner`<br>`pkg/apis/management.cattle.io/v3/cluster_template_types.go`<br>`pkg/apis/management.cattle.io/v3/compose_types.go` | `shell/models/management.cattle.io.nodetemplate.js`<br>`shell/models/management.cattle.io.nodepool.js` | — | — | `legacy` |
| **Windows nodes (RKE2 custom / wins)** (`windows-nodes`)<br>Windows worker support: windows controller, wins agent/CSI proxy versions, Windows cleanup variants of agent cleanup. | `pkg/controllers/managementuser/windows`<br>`pkg/apis/management.cattle.io/v3/windows_types.go`<br>`pkg/agent/clean` | `shell/edit/provisioning.cattle.io.cluster/tabs/Basics.vue` | `provisioning-core` (54 tests) | — | — |

Depends on: `prov-capr` → `cluster-registry`, `cloud-credentials`, `node-drivers`; `prov-nodedriver` → `prov-capr`, `node-drivers`; `prov-custom` → `prov-capr`; `node-drivers` → `settings`; `kdm` → `settings`; `prov-hosted` → `cluster-registry`, `cloud-credentials`; `harvester` → `prov-nodedriver`, `import`; `turtles` → `prov-capr`; `cluster-templates` → `cluster-registry`; `windows-nodes` → `prov-custom`

## Cluster Day-2 Operations

Snapshots/restore, cert and key rotation, upgrades, scaling, autoscaler.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Cluster autoscaler** (`cluster-autoscaler`)<br>Autoscaler chart deployment for machine pools, autoscaler UI card/tab. | `pkg/controllers/capr/autoscaler` | `shell/components/AutoscalerCard.vue`<br>`shell/components/AutoscalerTab.vue`<br>`shell/utils/autoscaler-utils.ts` | `provisioning-core` (54 tests)<br>`v2prov-provisioning` (23 tests) | — | — |
| **Etcd snapshots & restore** (`etcd-snapshots`)<br>Snapshot create/schedule/S3, restore, back-population, restore modes, retention, snapshot RBAC. | `pkg/controllers/operations/etcdsnapshotsave`<br>`pkg/controllers/operations/etcdsnapshotrestore`<br>`pkg/controllers/managementuser/snapshotbackpopulate`<br>`pkg/controllers/managementuser/snapshotextrametadata`<br>`pkg/controllers/capr/etcdmgmt`<br>`pkg/restoremode`<br>…+2 more | `shell/models/rke.cattle.io.etcdsnapshot.js`<br>`shell/models/operation.cattle.io.etcdsnapshotsave.js`<br>`shell/models/operation.cattle.io.etcdsnapshotrestore.js`<br>`shell/edit/provisioning.cattle.io.cluster/tabs/etcd`<br>`shell/dialog/PromptRestore.vue`<br>`shell/models/day-two-operation.js` | `day2-snapshots` (23 tests)<br>`v2prov-operations` (10 tests)<br>`v2prov-imported` (38 tests) | — | `v2prov-etcd-snapshot-backpopulate` |
| **Certificate rotation** (`cert-rotation`)<br>Rotate downstream cluster/agent certs; cert expiry tracking. | `pkg/controllers/operations/certificaterotation`<br>`pkg/controllers/management/certsexpiration`<br>`pkg/rkecerts` | `shell/dialog/RotateCertificatesDialog.vue`<br>`shell/models/operation.cattle.io.certificaterotation.js`<br>`shell/components/Certificates.vue` | `day2-certs-keys` (29 tests)<br>`v2prov-operations` (10 tests) | 1 specs<br>`pages/explorer/dashboard/certificates.spec.ts` | — |
| **Encryption key rotation** (`enc-key-rotation`)<br>Secrets-encryption key rotation for RKE2/K3s. | `pkg/controllers/operations/encryptionkeyrotation` | `shell/dialog/RotateEncryptionKeyDialog.vue`<br>`shell/models/operation.cattle.io.encryptionkeyrotation.js` | `day2-certs-keys` (29 tests)<br>`v2prov-operations` (10 tests) | — | — |
| **Kubernetes upgrades & upgrade strategy** (`k8s-upgrade`)<br>K8s version upgrades (concurrency, drain), system-upgrade-controller, k3s-based upgrader. | `pkg/controllers/management/k3sbasedupgrade`<br>`pkg/capr/planner`<br>`pkg/controllers/dashboard/systemcharts` | `shell/edit/provisioning.cattle.io.cluster/tabs/upgrade` | `upgrade` (9 tests) | — | `managed-system-upgrade-controller` |
| **Node & machine pool scaling** (`scaling`)<br>Scale machine pools/nodes up & down, node deletion. | `pkg/controllers/capr/machinedrain`<br>`pkg/controllers/dashboard/scaleavailable` | `shell/dialog/ScalePoolDownDialog.vue`<br>`shell/dialog/ScaleMachineDownDialog.vue` | `provisioning-core` (54 tests) | — | — |

Depends on: `cluster-autoscaler` → `prov-nodedriver`; `etcd-snapshots` → `prov-capr`; `cert-rotation` → `prov-capr`; `enc-key-rotation` → `prov-capr`; `k8s-upgrade` → `prov-capr`; `scaling` → `prov-nodedriver`

## Cluster Explorer & Kubernetes Resources

Dashboard, workloads, services, storage, RBAC resources, nodes, events.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Cluster dashboard & events** (`explorer-dashboard`)<br>Cluster overview: capacity, events, metrics tiles, component status, etcd info. | `pkg/api/steve/health` | `shell/pages/c/_cluster/explorer`<br>`shell/components/DashboardMetrics.vue`<br>`shell/components/EtcdInfoBanner.vue`<br>`shell/components/ResourceSummary.vue`<br>`shell/config/product/explorer.js` | — | 4 specs<br>`pages/explorer/dashboard/certificates.spec.ts`<br>`pages/explorer/dashboard/cluster-dashboard.spec.ts`<br>`pages/explorer/dashboard/events.spec.ts`<br>`pages/explorer2/index.spec.ts` | — |
| **Workloads (deployments, statefulsets, daemonsets, jobs, cronjobs, pods)** (`workloads`)<br>List/detail/create/edit, scale, redeploy, rollback, container shell/logs, resource popovers, workload dashboard. | `pkg/controllers/managementagent/workload`<br>`pkg/api/norman/customization/workload`<br>`pkg/api/norman/store/workload`<br>`pkg/api/norman/store/pod`<br>`pkg/controllers/managementagent/podresources` | `shell/list/workload.vue`<br>`shell/detail/workload`<br>`shell/edit/workload`<br>`shell/detail/pod.vue`<br>`shell/edit/pod.vue`<br>`shell/models/workload.js`<br>…+6 more | `workloads` (52 tests)<br>`rbac-resources` (86 tests) | 12 specs<br>`pages/explorer2/workloads/cronjobs.spec.ts`<br>`pages/explorer2/workloads/daemonsets.spec.ts`<br>`pages/explorer2/workloads/deployments.spec.ts`<br>`pages/explorer2/workloads/jobs.spec.ts`<br>…+8 more | — |
| **Service discovery (services, ingresses, HPA, DNS)** (`service-discovery`)<br>Services, ingresses (+ ingress hosts), HPA, endpoint & DNS record handling. | `pkg/controllers/managementagent/endpoints`<br>`pkg/controllers/managementagent/ingress`<br>`pkg/controllers/managementagent/ingresshostgen`<br>`pkg/controllers/managementagent/dnsrecord`<br>`pkg/controllers/managementagent/externalservice`<br>`pkg/controllers/managementagent/targetworkloadservice`<br>…+4 more | `shell/list/service.vue`<br>`shell/list/networking.k8s.io.ingress.vue`<br>`shell/edit/service.vue`<br>`shell/edit/networking.k8s.io.ingress`<br>`shell/edit/autoscaling.horizontalpodautoscaler`<br>`shell/detail/autoscaling.horizontalpodautoscaler`<br>…+3 more | `workloads` (52 tests)<br>`rbac-resources` (86 tests) | 3 specs<br>`pages/explorer/service-discovery/horizontal-pod-autoscalers.spec.ts`<br>`pages/explorer/service-discovery/ingress.spec.ts`<br>`pages/explorer/service-discovery/services.spec.ts` | — |
| **Storage (PV, PVC, StorageClass, ConfigMaps, Secrets)** (`storage`)<br>Persistent volumes, claims, storage classes, ConfigMaps, secrets (opaque, registry, TLS, SSH, basic). | `pkg/api/norman/store/storageclass`<br>`pkg/api/norman/customization/persistentvolumeclaim`<br>`pkg/api/norman/store/secret`<br>`pkg/controllers/managementuser/secret`<br>`pkg/api/norman/customization/secret` | `shell/list/persistentvolume.vue`<br>`shell/list/persistentvolumeclaim.vue`<br>`shell/edit/persistentvolume`<br>`shell/edit/persistentvolumeclaim.vue`<br>`shell/edit/storage.k8s.io.storageclass`<br>`shell/edit/configmap.vue`<br>…+8 more | `workloads` (52 tests)<br>`rbac-resources` (86 tests) | 9 specs<br>`pages/explorer2/storage/configmap-detail-title-bar.spec.ts`<br>`pages/explorer2/storage/configmap.spec.ts`<br>`pages/explorer2/storage/helm-release-secrets.spec.ts`<br>`pages/explorer2/storage/persistent-volume-claims.spec.ts`<br>…+5 more | — |
| **Network policies & isolation** (`network-policy`)<br>NetworkPolicy resource UI; project network isolation controller; Istio destination rules. | `pkg/controllers/managementuser/networkpolicy`<br>`pkg/apis/management.cattle.io/v3/network_policy_types.go` | `shell/edit/networking.k8s.io.networkpolicy`<br>`shell/edit/k8s.cni.cncf.io.networkattachmentdefinition.vue` | `workloads` (52 tests) | 1 specs<br>`pages/explorer/policy/network-policy.spec.ts` | — |
| **K8s RBAC & service-account resources** (`rbac-resources-ui`)<br>Roles, ClusterRoles, (Cluster)RoleBindings, ServiceAccounts, PodDisruptionBudgets. | `pkg/controllers/managementuser/rbac`<br>`pkg/controllers/managementuser/nsserviceaccount`<br>`pkg/controllers/managementagent/nsserviceaccount` | `shell/edit/rbac.authorization.k8s.io.role.vue`<br>`shell/edit/rbac.authorization.k8s.io.clusterrole.vue`<br>`shell/detail/rbac.authorization.k8s.io.role.vue`<br>`shell/list/rbac.authorization.k8s.io.clusterrolebinding.vue`<br>`shell/edit/serviceaccount.vue`<br>`shell/edit/policy.poddisruptionbudget.vue`<br>…+1 more | `rbac-resources` (86 tests)<br>`rbac-roletemplates` (142 tests) | 5 specs<br>`pages/explorer/more-resources/core/service-accounts.spec.ts`<br>`pages/explorer/more-resources/rbac/cluster-role-bindings.spec.ts`<br>`pages/explorer/more-resources/rbac/cluster-roles.spec.ts`<br>`pages/explorer/more-resources/rbac/role-bindings.spec.ts`<br>…+1 more | — |
| **Generic resource pages (list/detail/YAML/CRDs/describe)** (`generic-resources`)<br>Generic list/detail/create/edit engine for any k8s resource: YAML editor, CRD browsing, relationships, describe, table views. | `pkg/api/steve`<br>`pkg/api/scheme`<br>`pkg/schemas` | `shell/pages/c/_cluster/_product/_resource`<br>`shell/components/ResourceList`<br>`shell/components/ResourceDetail`<br>`shell/components/SortableTable`<br>`shell/components/ResourceTable.vue`<br>`shell/components/YamlEditor.vue`<br>…+5 more | `steve-api` (43 tests) | 7 specs<br>`components/code-mirror-shortcuts.spec.ts`<br>`components/sortable-table-checkbox-alignment.spec.ts`<br>`components/yaml-editor.spec.ts`<br>`pages/explorer/api/api-services.spec.ts`<br>…+3 more | — |

Depends on: `explorer-dashboard` → `cluster-registry`; `workloads` → `cluster-registry`; `service-discovery` → `workloads`; `storage` → `cluster-registry`; `network-policy` → `projects`; `rbac-resources-ui` → `members`; `generic-resources` → `cluster-registry`

## Projects, Namespaces & Quotas

Projects, namespaces, resource quotas, project-scoped secrets.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Projects** (`projects`)<br>Project CRUD, members, project roles, PSA, container default limits, project shells. | `pkg/project`<br>`pkg/api/norman/customization/project`<br>`pkg/api/steve/projects`<br>`pkg/controllers/management/auth/project_cluster`<br>`pkg/apis/project.cattle.io` | `shell/edit/management.cattle.io.project.vue`<br>`shell/pages/c/_cluster/_product/projectsnamespaces.vue`<br>`shell/components/ExplorerProjectsNamespaces.vue`<br>`shell/models/management.cattle.io.project.js` | `projects-namespaces` (127 tests) | 1 specs<br>`pages/explorer2/project-namespace.spec.ts` | — |
| **Namespaces** (`namespaces`)<br>Namespace CRUD, move between projects, labels, namespace filter, system namespaces. | `pkg/namespace`<br>`pkg/controllers/namespace`<br>`pkg/api/norman/customization/namespace`<br>`pkg/api/norman/store/namespace`<br>`pkg/controllers/managementagent/nslabels` | `shell/edit/namespace.vue`<br>`shell/list/namespace.vue`<br>`shell/detail/namespace.vue`<br>`shell/pages/c/_cluster/_product/namespaces.vue`<br>`shell/dialog/MoveNamespaceDialog.vue`<br>`shell/components/nav/NamespaceFilter.vue` | `projects-namespaces` (127 tests) | 2 specs<br>`pages/explorer2/namespace-picker.spec.ts`<br>`pages/explorer2/project-namespace.spec.ts` | — |
| **Resource quotas & container limits** (`quotas`)<br>Project/namespace resource quotas, extended resources, default container limits. | `pkg/resourcequota`<br>`pkg/controllers/managementuser/resourcequota`<br>`pkg/apis/management.cattle.io/v3/resource_quota_types.go` | `shell/components/ContainerResourceLimit.vue`<br>`shell/components/RcContainerResourceLimit.vue` | `projects-namespaces` (127 tests) | — | — |
| **Project-scoped secrets** (`project-secrets`)<br>Secrets scoped to a project and propagated to namespaces, incl. cross-cluster. | `pkg/auth/api/secrets`<br>`pkg/controllers/managementuser/secret` | `shell/edit/projectsecret.vue`<br>`shell/list/projectsecret.vue`<br>`shell/detail/projectsecret.vue`<br>`shell/pages/c/_cluster/explorer/projectsecret.vue` | `projects-namespaces` (127 tests)<br>`steve-api` (43 tests) | 1 specs<br>`pages/explorer2/storage/project-secrets.spec.ts` | — |

Depends on: `projects` → `cluster-registry`, `members`; `namespaces` → `projects`; `quotas` → `projects`; `project-secrets` → `projects`, `storage`

## Apps, Charts & Extensions

Catalog v2, chart install, UI extensions, rancher-managed charts.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Catalog v2: repositories, charts & apps** (`catalog`)<br>ClusterRepo (git/http/OCI), chart browse/install/upgrade/uninstall wizard, installed apps, operations log. | `pkg/catalogv2`<br>`pkg/helm`<br>`pkg/api/steve/catalog`<br>`pkg/apis/catalog.cattle.io`<br>`pkg/controllers/dashboard/helm` | `shell/pages/c/_cluster/apps`<br>`shell/list/catalog.cattle.io.app.vue`<br>`shell/list/catalog.cattle.io.clusterrepo.vue`<br>`shell/edit/catalog.cattle.io.clusterrepo.vue`<br>`shell/detail/catalog.cattle.io.app.vue`<br>`shell/store/catalog.ts`<br>…+7 more | `catalog-charts` (106 tests) | 5 specs<br>`pages/charts/chart-install-wizard.spec.ts`<br>`pages/explorer/apps/charts.spec.ts`<br>`pages/explorer/apps/index.spec.ts`<br>`pages/explorer/apps/repositories.spec.ts`<br>…+1 more | — |
| **Rancher-managed system charts** (`system-charts`)<br>Rancher-installed charts: webhook, fleet, remotedialer-proxy, turtles, system-upgrade-controller, CSP adapter; managed chart operations. | `pkg/controllers/dashboard/systemcharts`<br>`pkg/controllers/dashboard/webhookchart`<br>`pkg/controllers/dashboard/fleetcharts`<br>`pkg/controllers/dashboard/chart`<br>`pkg/controllers/provisioningv2/managedchart`<br>`pkg/managedcharts` | — | `catalog-charts` (106 tests) | — | `fleet`<br>`turtles` |
| **UI extensions (plugins)** (`ui-extensions`)<br>Extension catalog repos, install/uninstall/upgrade, developer load, compatibility, extension API surface (`shell/core`). | `pkg/controllers/dashboard/plugin`<br>`pkg/apis/ui.cattle.io` | `shell/pages/c/_cluster/uiplugins`<br>`shell/core`<br>`shell/store/uiplugins.ts`<br>`shell/utils/uiplugins.ts`<br>`shell/dialog/InstallExtensionDialog.vue`<br>`shell/dialog/AddExtensionReposDialog.vue`<br>…+5 more | `catalog-charts` (106 tests) | 7 specs<br>`pages/extensions/cert-manager/certificate-detail.spec.ts`<br>`pages/extensions/cert-manager/certificate.spec.ts`<br>`pages/extensions/cert-manager/issuer.spec.ts`<br>`pages/extensions/cert-manager/overview.spec.ts`<br>…+3 more | `uiextension` |
| **Chart-driven integrations (Monitoring, Logging, Istio, Gatekeeper…)** (`app-charts-feat`)<br>UI and install flows for partner charts (see Observability category). | `pkg/monitoring` | `shell/chart` | `catalog-charts` (106 tests)<br>`integrations` (20 tests) | 7 specs<br>`pages/charts/chart-install-wizard.spec.ts`<br>`pages/charts/compliance.spec.ts`<br>`pages/charts/logging.spec.ts`<br>`pages/charts/monitoring-istio.spec.ts`<br>…+3 more | — |

Depends on: `catalog` → `cluster-registry`; `system-charts` → `catalog`, `settings`; `ui-extensions` → `catalog`; `app-charts-feat` → `catalog`

## Continuous Delivery (Fleet)

GitRepos, HelmOps, bundles, workspaces, policy.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Fleet GitRepos** (`fleet-gitrepo`)<br>GitRepo create/edit (paths, targets, secrets, polling, OCI), force update, status. | `pkg/fleet`<br>`pkg/controllers/provisioningv2/fleetcluster` | `shell/edit/fleet.cattle.io.gitrepo.vue`<br>`shell/detail/fleet.cattle.io.gitrepo.vue`<br>`shell/list/fleet.cattle.io.gitrepo.vue`<br>`shell/components/fleet/GitRepo*.vue`<br>`shell/dialog/GitRepoForceUpdateDialog.vue`<br>`shell/models/fleet.cattle.io.gitrepo.js` | `fleet` (20 tests) | 4 specs<br>`pages/fleet/gitrepo-oci-polling.spec.ts`<br>`pages/fleet/gitrepo-subpaths.spec.ts`<br>`pages/fleet/gitrepo-target-clusters.spec.ts`<br>`pages/fleet/gitrepo.spec.ts` | `continuous-delivery`<br>`fleet` |
| **Fleet HelmOps** (`fleet-helmop`)<br>HelmOp (Helm chart deployment via Fleet), AppCo charts. | `pkg/fleet` | `shell/edit/fleet.cattle.io.helmop.vue`<br>`shell/detail/fleet.cattle.io.helmop.vue`<br>`shell/list/fleet.cattle.io.helmop.vue`<br>`shell/components/fleet/HelmOp*.vue`<br>`shell/pages/c/_cluster/fleet/application`<br>`shell/dialog/HelmOpForceUpdateDialog.vue` | `fleet` (20 tests) | 2 specs<br>`pages/fleet/helmop-wizard.spec.ts`<br>`pages/fleet/helmop.spec.ts` | `continuous-delivery` |
| **Fleet clusters, groups & registration** (`fleet-clusters`)<br>Fleet cluster targets, cluster groups, registration tokens, fleet cluster sync from provisioning. | `pkg/controllers/provisioningv2/fleetcluster`<br>`pkg/controllers/dashboard/clusterregistrationtoken` | `shell/list/fleet.cattle.io.cluster.vue`<br>`shell/edit/fleet.cattle.io.cluster.vue`<br>`shell/edit/fleet.cattle.io.clustergroup.vue`<br>`shell/list/fleet.cattle.io.clustergroup.vue`<br>`shell/components/fleet/FleetClusters.vue`<br>`shell/components/fleet/FleetClusterTargets`<br>…+3 more | `fleet` (20 tests) | 4 specs<br>`pages/fleet/cluster-groups.spec.ts`<br>`pages/fleet/fleet-cluster-target-display-name.spec.ts`<br>`pages/fleet/fleet-clusters.spec.ts`<br>`pages/fleet/resources/cluster-registration-tokens.spec.ts` | — |
| **Fleet workspaces, bundles & policy** (`fleet-workspaces`)<br>Workspaces (incl. back-population), bundles, bundle namespace mappings, GitRepoRestrictions, fleet policy, dashboard. | `pkg/controllers/provisioningv2/fleetworkspace`<br>`pkg/controllers/dashboard/fleetcharts` | `shell/pages/c/_cluster/fleet`<br>`shell/edit/management.cattle.io.fleetworkspace.vue`<br>`shell/list/management.cattle.io.fleetworkspace.vue`<br>`shell/list/fleet.cattle.io.bundle.vue`<br>`shell/edit/fleet.cattle.io.policy.vue`<br>`shell/components/fleet/FleetPolicy*.vue`<br>…+6 more | `fleet` (20 tests) | 8 specs<br>`pages/fleet/dashboard.spec.ts`<br>`pages/fleet/resources/bundle-namespace-mappings.spec.ts`<br>`pages/fleet/resources/bundles.spec.ts`<br>`pages/fleet/resources/cluster-registration-tokens.spec.ts`<br>…+4 more | `provisioningv2-fleet-workspace-back-population` |

Depends on: `fleet-gitrepo` → `fleet-workspaces`; `fleet-helmop` → `fleet-workspaces`; `fleet-clusters` → `cluster-registry`; `fleet-workspaces` → `cluster-registry`

## Observability & Security Add-ons

Monitoring, logging, Istio, Gatekeeper, compliance/CIS, NeuVector, Longhorn, backup/restore.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Monitoring (Prometheus/Grafana/Alertmanager)** (`monitoring`)<br>rancher-monitoring chart UI: install, dashboards, receivers/routes, PrometheusRule, ServiceMonitor/PodMonitor, configurable dashboards. | `pkg/monitoring` | `shell/pages/c/_cluster/monitoring`<br>`shell/edit/monitoring.coreos.com.alertmanagerconfig`<br>`shell/edit/monitoring.coreos.com.prometheusrule`<br>`shell/edit/monitoring.coreos.com.receiver`<br>`shell/chart/monitoring`<br>`shell/chart/rancher-monitoring-dashboards`<br>…+8 more | `catalog-charts` (106 tests) | 1 specs<br>`pages/charts/v2-monitoring.spec.ts` | `ui-configurable-dashboards` |
| **Logging (Banzai/Logging operator)** (`logging`)<br>Flows, ClusterFlows, Outputs, ClusterOutputs UI. | — | `shell/pages/c/_cluster/logging`<br>`shell/edit/logging.banzaicloud.io.flow.vue`<br>`shell/edit/logging.banzaicloud.io.output`<br>`shell/edit/logging-flow`<br>`shell/chart/logging`<br>`shell/config/product/logging.js`<br>…+4 more | `catalog-charts` (106 tests) | 1 specs<br>`pages/charts/logging.spec.ts` | — |
| **Istio** (`istio`)<br>Istio overview, virtual services & destination rules UI. | — | `shell/pages/c/_cluster/istio`<br>`shell/chart/istio.vue`<br>`shell/edit/networking.istio.io.destinationrule`<br>`shell/config/product/istio.js` | `catalog-charts` (106 tests) | 1 specs<br>`pages/charts/monitoring-istio.spec.ts` | `istio-virtual-service-ui` |
| **OPA Gatekeeper** (`gatekeeper`)<br>Gatekeeper constraints & templates UI. | — | `shell/pages/c/_cluster/gatekeeper`<br>`shell/edit/constraints.gatekeeper.sh.constraint`<br>`shell/detail/constraints.gatekeeper.sh.constraint.vue`<br>`shell/chart/gatekeeper.vue`<br>`shell/utils/gatekeeper`<br>`shell/config/product/gatekeeper.js` | `catalog-charts` (106 tests) | 1 specs<br>`pages/charts/opa-gatekeeper.spec.ts` | — |
| **Compliance / CIS scans** (`compliance`)<br>ClusterScan, profiles, benchmarks, reports (rancher-compliance / CIS). | `pkg/apis/management.cattle.io/v3/cluster_scan_types.go` | `shell/edit/compliance.cattle.io.clusterscan.vue`<br>`shell/detail/compliance.cattle.io.clusterscan.vue`<br>`shell/list/compliance.cattle.io.clusterscan.vue`<br>`shell/models/compliance.cattle.io.clusterscan.js`<br>`shell/config/product/compliance.js`<br>`shell/edit/compliance.cattle.io.clusterscanbenchmark.vue`<br>…+1 more | `catalog-charts` (106 tests) | 1 specs<br>`pages/charts/compliance.spec.ts` | — |
| **Rancher backup & restore** (`backup-restore`)<br>rancher-backup chart: Backup / Restore resources. | — | `shell/edit/resources.cattle.io.backup.vue`<br>`shell/edit/resources.cattle.io.restore.vue`<br>`shell/chart/rancher-backup`<br>`shell/config/product/backup.js` | `catalog-charts` (106 tests) | 1 specs<br>`pages/charts/rancher-backup.spec.ts` | — |
| **NeuVector & Longhorn integrations** (`neuvector-longhorn`)<br>Product overview pages launching partner UIs; chart installs. | — | `shell/pages/c/_cluster/neuvector`<br>`shell/pages/c/_cluster/longhorn`<br>`shell/config/product/neuvector.js`<br>`shell/config/product/longhorn.js` | `integrations` (20 tests) | — | — |
| **Cert-manager extension** (`cert-manager-ext`)<br>UI extension for cert-manager Certificates/Issuers. | — | `pkg/cert-manager` | — | 4 specs<br>`pages/extensions/cert-manager/certificate-detail.spec.ts`<br>`pages/extensions/cert-manager/certificate.spec.ts`<br>`pages/extensions/cert-manager/issuer.spec.ts`<br>`pages/extensions/cert-manager/overview.spec.ts` | — |

Depends on: `monitoring` → `catalog`; `logging` → `catalog`; `istio` → `catalog`; `gatekeeper` → `catalog`; `compliance` → `catalog`; `backup-restore` → `catalog`; `neuvector-longhorn` → `catalog`; `cert-manager-ext` → `ui-extensions`

## APIs & Developer Interfaces

Steve, Norman (v3), v3-public, ext.cattle.io, VAI, kubectl shell, CLI, kubeconfig.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Kubectl shell, node shell, pod shell & SSH** (`shell-terminals`)<br>In-browser kubectl shell, container shell, machine SSH/SSH key download. | `pkg/kubectl`<br>`pkg/logserver` | `shell/components/Window`<br>`shell/components/nav/WindowManager`<br>`shell/store/wm.ts` | `cli-shell` (12 tests) | — | `cluster-shell`<br>`node-shell`<br>`pod-shell` |
| **Steve API (/v1) & schemas** (`steve-api`)<br>Aggregated k8s API with schema, pagination/filter/sort, watch, counts. | `pkg/api/steve`<br>`pkg/schemas`<br>`pkg/types`<br>`pkg/api/scheme` | `shell/plugins/steve`<br>`shell/plugins/dashboard-store`<br>`shell/utils/pagination-utils.ts`<br>`shell/utils/pagination-wrapper.ts`<br>`shell/models/steve-schema.ts` | `steve-api` (43 tests) | 1 specs<br>`pages/explorer/dashboard/websockets/connection.spec.ts` | — |
| **VAI (SQL-backed cache) / server-side pagination** (`vai`)<br>Steve SQLite cache with server-side pagination, filters, sorting, namespace filter params. | `pkg/features` | `shell/utils/pagination-utils.ts`<br>`shell/utils/namespace-filter-params.ts`<br>`shell/components/PaginatedResourceTable.vue`<br>`shell/components/SortableTable`<br>`shell/config/pagination-table-headers.js` | `steve-api` (43 tests) | — | — |
| **Norman API (/v3) & v3-public** (`norman-api`)<br>Legacy v3 API, stores & customizations; unauthenticated /v3-public (login, auth providers, settings). | `pkg/api/norman`<br>`pkg/schemas/management.cattle.io`<br>`pkg/auth/providers/publicapi` | `shell/plugins/dashboard-store/mutations.js` | `rbac-roletemplates` (142 tests)<br>`workloads` (52 tests) | — | `v3-public` |
| **Extension API server (ext.cattle.io)** (`ext-api`)<br>Aggregated API: Token, Kubeconfig, PasswordChangeRequest, SelfUser, GroupMembershipRefreshRequest, UserActivity. | `pkg/ext`<br>`pkg/apis/ext.cattle.io` | `shell/models/ext.cattle.io.kubeconfig.ts`<br>`shell/models/ext.cattle.io.passwordchangerequest.js`<br>`shell/models/ext.cattle.io.selfuser.js`<br>`shell/models/ext.cattle.io.groupmembershiprefreshrequest.js`<br>`shell/list/ext.cattle.io.kubeconfig.vue` | `auth-tokens` (171 tests)<br>`auth-users` (92 tests) | 1 specs<br>`pages/manager/kubeconfig.spec.ts` | — |
| **Kubeconfig generation & download** (`kubeconfig`)<br>Download cluster kubeconfig, ext kubeconfig resource, default/max TTL, ACE contexts. | `pkg/kubeconfig`<br>`pkg/ext/stores/kubeconfig`<br>`pkg/provisioningv2/kubeconfig` | `shell/list/ext.cattle.io.kubeconfig.vue`<br>`shell/models/ext.cattle.io.kubeconfig.ts` | `auth-tokens` (171 tests) | 1 specs<br>`pages/manager/kubeconfig.spec.ts` | — |
| **Rancher CLI & downloads** (`cli`)<br>Rancher CLI (external repo) download links and login flows. | — | `shell/pages/about.vue` | `cli-shell` (12 tests) | — | — |

Depends on: `shell-terminals` → `cluster-registry`, `cluster-proxy`; `steve-api` → `login`; `vai` → `steve-api`; `norman-api` → `login`; `ext-api` → `tokens`; `kubeconfig` → `tokens`; `cli` → `settings`

## Prime & Enterprise

SCC registration, AppCo, Prime-only UI, telemetry.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **SUSE Customer Center registration (Prime)** (`scc`)<br>Registration CR, SCC deployer, offline/online registration, Prime UI. | `pkg/scc`<br>`pkg/apis/management.cattle.io/v3/managed_chart.go` | `pkg/rancher-prime/pages`<br>`pkg/rancher-prime/components`<br>`pkg/rancher-prime/config`<br>`shell/models/management.cattle.io.registration.js` | `release-infra` (10 tests) | 1 specs<br>`pages/generic/prime.spec.ts` | — |
| **SUSE Application Collection (AppCo)** (`appco`)<br>AppCo chart catalogue, image listing, Fleet AppCo apps. | `pkg/image/appco` | `shell/pages/c/_cluster/fleet/application/suse-app-collection`<br>`shell/components/fleet/AppCo*.vue`<br>`shell/utils/fleet-appco.ts` | `catalog-charts` (106 tests) | — | — |
| **Telemetry** (`telemetry`)<br>Telemetry collection controllers & schemas. | `pkg/telemetry`<br>`pkg/apis/telemetry.cattle.io` | — | — | — | — |
| **Rancher server metrics** (`metrics`)<br>Prometheus metrics endpoint for server/controllers. | `pkg/metrics` | — | — | — | — |

Depends on: `scc` → `settings`; `appco` → `fleet-helmop`; `telemetry` → `settings`

## Install, Upgrade & Distribution

Helm chart, images/airgap, rancher upgrade, build and packaging.

| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |
|---|---|---|---|---|---|
| **Rancher Helm chart install & HA** (`helm-install`)<br>rancher helm chart, TLS sources, bootstrap, HA leader election, values schema. | `chart`<br>`pkg/rancher`<br>`pkg/multiclustermanager/deferred.go` | — | `release-infra` (10 tests) | — | — |
| **System images, airgap & image lists** (`images-airgap`)<br>Image lists (rancher-images.txt), origins, airgap helper, system-default-registry. | `pkg/image`<br>`hack/airgap` | — | `provisioning-environments` (29 tests) | — | — |
| **Packaging, build & release tooling** (`packaging`)<br>Dockerfiles, package scripts, entrypoints, scripts/, updatecli, codegen. | `package`<br>`scripts`<br>`Dockerfile.runtime`<br>`Makefile`<br>`updatecli`<br>`pkg/codegen` | `scripts`<br>`creators` | — | — | — |
| **Rancher server upgrade & migrations** (`rancher-upgrade`)<br>In-place upgrade, data migrations, driver migration, chart upgrades. | `pkg/rancher/migrations.go`<br>`pkg/rancher/driver_migration.go`<br>`pkg/features/migrate.go` | — | `release-infra` (10 tests) | — | — |

Depends on: `helm-install` → `bootstrap`; `images-airgap` → `registries`; `rancher-upgrade` → `helm-install`

## Backend feature flags

Defined in `rancher/pkg/features/feature.go`. The UI reads them through `shell/store/features.js` and `shell/config/features.js`.

| Flag | Features gated |
|---|---|
| `aggregated-roletemplates` | `role-templates` |
| `audit-log-username` | `audit` |
| `clean-stale-secrets` | `impersonation` |
| `cluster-agent-scheduling-customization` | `agents` |
| `cluster-shell` | `shell-terminals` |
| `continuous-delivery` | `fleet-gitrepo`, `fleet-helmop` |
| `fleet` | `system-charts`, `fleet-gitrepo` |
| `harvester` | `harvester` |
| `harvester-baremetal-container-workload` | `harvester` |
| `hide-local-auth-provider` | `authprov-config` |
| `imported-day-2-ops` | `import` |
| `istio-virtual-service-ui` | `istio` |
| `legacy` | `cluster-templates` |
| `managed-system-upgrade-controller` | `k8s-upgrade` |
| `multi-cluster-management-agent` | `agents` |
| `node-shell` | `shell-terminals` |
| `oidc-provider` | `rancher-oidc` |
| `pod-shell` | `shell-terminals` |
| `provisioningprebootstrap` | `prov-capr` |
| `provisioningv2` | `prov-capr` |
| `provisioningv2-fleet-workspace-back-population` | `fleet-workspaces` |
| `rke2` | `prov-capr` |
| `token-hashing` | `tokens` |
| `turtles` | `turtles`, `system-charts` |
| `ui-configurable-dashboards` | `monitoring` |
| `uiextension` | `ui-extensions` |
| `v2prov-etcd-snapshot-backpopulate` | `etcd-snapshots` |
| `v3-public` | `login`, `norman-api` |

Flags in `feature.go` that gate behaviour inside a feature rather than a whole feature, so they are not listed above: `unsupported-storage-drivers`, `multi-cluster-management`, `consistent-hashing-cluster-ownership`, `crt-token-ttl-rotation`, `ui-configurable-tables`.

## Gaps: features without e2e coverage

No backend e2e test area and no Cypress spec is linked to these features. Some may be covered by unit tests or by tests I did not link, so confirm each one.

| Feature | Category | Backend code | UI code |
|---|---|---|---|
| `inactivity` Session timeout / inactivity | Platform & Administration | yes | yes |
| `cluster-templates` Cluster templates & RKE1 / legacy | Cluster Provisioning | yes | yes |
| `telemetry` Telemetry | Prime & Enterprise | yes | — |
| `metrics` Rancher server metrics | Prime & Enterprise | yes | — |
| `packaging` Packaging, build & release tooling | Install, Upgrade & Distribution | yes | yes |
| `shared-infra` Shared libraries (no user-facing feature) | Platform & Administration | yes | — |

### Covered at one layer only

| Feature | Covered by | Missing |
|---|---|---|
| `branding-ui` Branding, banners & custom links | Cypress | backend e2e |
| `home` Home page & cluster list landing | Cypress | backend e2e |
| `nav-shell` Navigation shell (top menu, side nav, namespace filter, preferences) | Cypress | backend e2e |
| `about-diag` About, version, diagnostics, licenses, 404 | Cypress | backend e2e |
| `navlinks` Custom navigation links | backend e2e | Cypress spec |
| `authprov-oauth` OAuth providers (GitHub, GitHub App, Google, Azure AD) | Cypress | backend e2e |
| `audit` Audit logging | backend e2e | Cypress spec |
| `cluster-proxy` Cluster/k8s proxy, meta proxy & remotedialer proxy | backend e2e | Cypress spec |
| `kdm` Kubernetes version metadata (KDM) & channel server | backend e2e | Cypress spec |
| `cluster-autoscaler` Cluster autoscaler | backend e2e | Cypress spec |
| `etcd-snapshots` Etcd snapshots & restore | backend e2e | Cypress spec |
| `enc-key-rotation` Encryption key rotation | backend e2e | Cypress spec |
| `k8s-upgrade` Kubernetes upgrades & upgrade strategy | backend e2e | Cypress spec |
| `scaling` Node & machine pool scaling | backend e2e | Cypress spec |
| `explorer-dashboard` Cluster dashboard & events | Cypress | backend e2e |
| `shell-terminals` Kubectl shell, node shell, pod shell & SSH | backend e2e | Cypress spec |
| `quotas` Resource quotas & container limits | backend e2e | Cypress spec |
| `neuvector-longhorn` NeuVector & Longhorn integrations | backend e2e | Cypress spec |
| `vai` VAI (SQL-backed cache) / server-side pagination | backend e2e | Cypress spec |
| `norman-api` Norman API (/v3) & v3-public | backend e2e | Cypress spec |
| `cli` Rancher CLI & downloads | backend e2e | Cypress spec |
| `appco` SUSE Application Collection (AppCo) | backend e2e | Cypress spec |
| `windows-nodes` Windows nodes (RKE2 custom / wins) | backend e2e | Cypress spec |

## Appendix: code not mapped to any feature

Completeness check: backend packages and UI entries that no feature above references. Most are shared infrastructure, generated code or types.

### Backend packages (0), grouped by prefix

| Prefix | Packages |
|---|---|

### UI entries (1)

`shell/list/utils`
