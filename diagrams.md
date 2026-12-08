# Feature relationship diagrams

Mermaid diagrams (render on GitHub, GitLab and most IDEs). Standalone SVGs: [`coverage-by-category.svg`](coverage-by-category.svg), [`category-map.svg`](category-map.svg).

![category map](category-map.svg)

## 1. System architecture (layers)

```mermaid
flowchart TB
  subgraph UI["dashboard/ (Vue UI + extensions)"]
    shell["shell/: pages, edit/list/detail, models, store"]
    pkgs["pkg/: aks, eks, gke, imported, harvester-manager, cert-manager, rancher-prime, kubectl-explain"]
    ext["UI extensions (installed from catalog)"]
  end
  subgraph API["rancher/ API layer"]
    steve["Steve /v1 (pkg/api/steve)"]
    norman["Norman /v3 + v3-public (pkg/api/norman)"]
    extapi["ext.cattle.io (pkg/ext)"]
    authn["Auth (pkg/auth, pkg/oidc)"]
    proxy["Proxies: k8s, meta, tunnel"]
  end
  subgraph CTL["rancher/ controllers (pkg/controllers)"]
    mgmt["management: auth, cluster, drivers, hosted"]
    prov["capr + provisioningv2 + operations"]
    dash["dashboard: charts, fleet, plugins"]
    down["managementuser / managementagent (downstream)"]
  end
  subgraph DS["Downstream clusters"]
    agent["cattle-cluster-agent / system-agent"]
    k8s["RKE2 / K3s / hosted / imported"]
  end
  shell --> steve
  shell --> norman
  shell --> extapi
  pkgs --> steve
  ext --> shell
  steve --> authn
  norman --> authn
  extapi --> authn
  steve --> mgmt
  steve --> prov
  steve --> dash
  mgmt --> proxy
  prov --> proxy
  proxy -. tunnel .-> agent
  agent --> down
  down --> k8s
  prov --> k8s
```

## 2. Category dependency map

An edge means a feature in the source category depends on a feature in the target category. It is aggregated from each feature's `deps`; the number is the count of dependencies.

```mermaid
flowchart LR
  platform["Platform & Administration"]
  authn["Authentication & Identity"]
  authz["Authorization & Access Control"]
  mcm["Multi-cluster Management"]
  prov["Cluster Provisioning"]
  day2["Cluster Day-2 Operations"]
  explorer["Cluster Explorer & Kubernetes Resources"]
  projects["Projects, Namespaces & Quotas"]
  apps["Apps, Charts & Extensions"]
  gitops["Continuous Delivery (Fleet)"]
  obs["Observability & Security Add-ons"]
  api["APIs & Developer Interfaces"]
  prime["Prime & Enterprise"]
  ops["Install, Upgrade & Distribution"]
  api -->|4| authn
  api -->|2| mcm
  api -->|1| platform
  apps -->|1| mcm
  apps -->|1| platform
  authn -->|2| platform
  authz -->|1| authn
  authz -->|2| projects
  day2 -->|6| prov
  explorer -->|1| authz
  explorer -->|4| mcm
  explorer -->|1| projects
  gitops -->|2| mcm
  mcm -->|2| authn
  mcm -->|1| platform
  obs -->|8| apps
  ops -->|1| mcm
  ops -->|1| platform
  platform -->|1| authn
  platform -->|1| mcm
  prime -->|1| gitops
  prime -->|2| platform
  projects -->|1| authz
  projects -->|1| explorer
  projects -->|1| mcm
  prov -->|6| mcm
  prov -->|2| platform
```

## 3. Platform & Administration

Server bootstrap, settings, feature flags, branding, global UI shell. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  settings["Global settings"]
  feature_flags["Feature flags"]
  bootstrap["Server bootstrap & default data"]
  branding_ui["Branding, banners & custom links"]
  home["Home page & cluster list landing"]
  nav_shell["Navigation shell (top menu, side nav, namespace filter, preferences)"]
  about_diag["About, version, diagnostics, licenses, 404"]
  navlinks["Custom navigation links"]
  inactivity["Session timeout / inactivity"]
  shared_infra["Shared libraries (no user-facing feature)"]
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  login(["Login / logout / first login"])
  feature_flags --> settings
  branding_ui --> settings
  home --> cluster_registry
  inactivity --> settings
  inactivity --> login
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class settings both;
  class feature_flags both;
  class bootstrap both;
  class branding_ui ui;
  class home ui;
  class nav_shell ui;
  class about_diag ui;
  class navlinks be;
  class inactivity none;
  class shared_infra none;
  class cluster_registry ext;
  class login ext;
```

## 4. Authentication & Identity

Login, external auth providers, tokens, users, SCIM, Rancher as OIDC provider. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  login["Login / logout / first login"]
  authprov_ldap["LDAP / Active Directory / OpenLDAP"]
  authprov_saml["SAML providers (Okta, Keycloak, Ping, ADFS, Shibboleth, generic)"]
  authprov_oidc["OIDC providers (Keycloak OIDC, generic OIDC, Cognito)"]
  authprov_oauth["OAuth providers (GitHub, GitHub App, Google, Azure AD)"]
  authprov_config["Auth provider configuration & lifecycle"]
  users["Users & groups"]
  user_retention["User retention & activity"]
  tokens["API tokens & kubeconfig tokens"]
  scim["SCIM provisioning"]
  rancher_oidc["Rancher as OIDC provider"]
  ace_kubeapi_auth["Kube-API authentication (ACE, token review, JWT auth)"]
  audit["Audit logging"]
  settings(["Global settings"])
  login --> settings
  authprov_ldap --> login
  authprov_saml --> login
  authprov_oidc --> login
  authprov_oauth --> login
  authprov_config --> login
  users --> login
  user_retention --> users
  user_retention --> settings
  tokens --> login
  scim --> authprov_config
  scim --> users
  rancher_oidc --> users
  ace_kubeapi_auth --> tokens
  audit --> users
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class login both;
  class authprov_ldap both;
  class authprov_saml both;
  class authprov_oidc both;
  class authprov_oauth ui;
  class authprov_config both;
  class users both;
  class user_retention both;
  class tokens both;
  class scim be;
  class rancher_oidc both;
  class ace_kubeapi_auth both;
  class audit be;
  class settings ext;
```

## 5. Authorization & Access Control

Global/cluster/project roles, bindings, impersonation, PSA. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  global_roles["Global roles & bindings"]
  role_templates["Cluster / project role templates"]
  members["Cluster & project membership (CRTB / PRTB)"]
  impersonation["Impersonation & user-context API access"]
  psa["Pod Security Admission templates"]
  projects(["Projects"])
  users(["Users & groups"])
  global_roles --> users
  role_templates --> global_roles
  members --> role_templates
  members --> projects
  impersonation --> members
  psa --> projects
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class global_roles both;
  class role_templates both;
  class members both;
  class impersonation be;
  class psa both;
  class projects ext;
  class users ext;
```

## 6. Multi-cluster Management

Cluster registry, import, agents, tunnels and connectivity. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  cluster_registry["Cluster registry (management & provisioning clusters)"]
  import["Import existing clusters"]
  agents["Cluster agent, tunnels & agent upgrade"]
  cluster_proxy["Cluster/k8s proxy, meta proxy & remotedialer proxy"]
  cluster_nodes["Nodes & machines (management view)"]
  cloud_credentials["Cloud credentials"]
  registries["Cluster registries & system default registry"]
  login(["Login / logout / first login"])
  settings(["Global settings"])
  cluster_registry --> login
  import --> cluster_registry
  import --> agents
  agents --> cluster_registry
  cluster_proxy --> agents
  cluster_nodes --> cluster_registry
  cloud_credentials --> login
  registries --> settings
  registries --> cluster_registry
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class cluster_registry both;
  class import both;
  class agents both;
  class cluster_proxy be;
  class cluster_nodes both;
  class cloud_credentials both;
  class registries both;
  class login ext;
  class settings ext;
```

## 7. Cluster Provisioning

RKE2/K3s provisioning (node driver, custom), CAPI/Turtles, hosted K8s, Harvester. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  prov_capr["RKE2 / K3s provisioning engine (CAPR, planner)"]
  prov_nodedriver["Node-driver (machine) provisioning"]
  prov_custom["Custom cluster provisioning"]
  node_drivers["Node drivers & kontainer drivers"]
  kdm["Kubernetes version metadata (KDM) & channel server"]
  prov_hosted["Hosted Kubernetes (AKS / EKS / GKE / ACK)"]
  harvester["Harvester integration"]
  turtles["Cluster API (Turtles) & CAPI clusters"]
  cluster_templates["Cluster templates & RKE1 / legacy"]
  windows_nodes["Windows nodes (RKE2 custom / wins)"]
  cloud_credentials(["Cloud credentials"])
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  import(["Import existing clusters"])
  settings(["Global settings"])
  prov_capr --> cluster_registry
  prov_capr --> cloud_credentials
  prov_capr --> node_drivers
  prov_nodedriver --> prov_capr
  prov_nodedriver --> node_drivers
  prov_custom --> prov_capr
  node_drivers --> settings
  kdm --> settings
  prov_hosted --> cluster_registry
  prov_hosted --> cloud_credentials
  harvester --> prov_nodedriver
  harvester --> import
  turtles --> prov_capr
  cluster_templates --> cluster_registry
  windows_nodes --> prov_custom
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class prov_capr both;
  class prov_nodedriver both;
  class prov_custom both;
  class node_drivers both;
  class kdm be;
  class prov_hosted both;
  class harvester both;
  class turtles both;
  class cluster_templates none;
  class windows_nodes be;
  class cloud_credentials ext;
  class cluster_registry ext;
  class import ext;
  class settings ext;
```

## 8. Cluster Day-2 Operations

Snapshots/restore, cert and key rotation, upgrades, scaling, autoscaler. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  cluster_autoscaler["Cluster autoscaler"]
  etcd_snapshots["Etcd snapshots & restore"]
  cert_rotation["Certificate rotation"]
  enc_key_rotation["Encryption key rotation"]
  k8s_upgrade["Kubernetes upgrades & upgrade strategy"]
  scaling["Node & machine pool scaling"]
  prov_capr(["RKE2 / K3s provisioning engine (CAPR, planner)"])
  prov_nodedriver(["Node-driver (machine) provisioning"])
  cluster_autoscaler --> prov_nodedriver
  etcd_snapshots --> prov_capr
  cert_rotation --> prov_capr
  enc_key_rotation --> prov_capr
  k8s_upgrade --> prov_capr
  scaling --> prov_nodedriver
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class cluster_autoscaler be;
  class etcd_snapshots be;
  class cert_rotation both;
  class enc_key_rotation be;
  class k8s_upgrade be;
  class scaling be;
  class prov_capr ext;
  class prov_nodedriver ext;
```

## 9. Cluster Explorer & Kubernetes Resources

Dashboard, workloads, services, storage, RBAC resources, nodes, events. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  explorer_dashboard["Cluster dashboard & events"]
  workloads["Workloads (deployments, statefulsets, daemonsets, jobs, cronjobs, pods)"]
  service_discovery["Service discovery (services, ingresses, HPA, DNS)"]
  storage["Storage (PV, PVC, StorageClass, ConfigMaps, Secrets)"]
  network_policy["Network policies & isolation"]
  rbac_resources_ui["K8s RBAC & service-account resources"]
  generic_resources["Generic resource pages (list/detail/YAML/CRDs/describe)"]
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  members(["Cluster & project membership (CRTB / PRTB)"])
  projects(["Projects"])
  explorer_dashboard --> cluster_registry
  workloads --> cluster_registry
  service_discovery --> workloads
  storage --> cluster_registry
  network_policy --> projects
  rbac_resources_ui --> members
  generic_resources --> cluster_registry
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class explorer_dashboard ui;
  class workloads both;
  class service_discovery both;
  class storage both;
  class network_policy both;
  class rbac_resources_ui both;
  class generic_resources both;
  class cluster_registry ext;
  class members ext;
  class projects ext;
```

## 10. Projects, Namespaces & Quotas

Projects, namespaces, resource quotas, project-scoped secrets. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  projects["Projects"]
  namespaces["Namespaces"]
  quotas["Resource quotas & container limits"]
  project_secrets["Project-scoped secrets"]
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  members(["Cluster & project membership (CRTB / PRTB)"])
  storage(["Storage (PV, PVC, StorageClass, ConfigMaps, Secrets)"])
  projects --> cluster_registry
  projects --> members
  namespaces --> projects
  quotas --> projects
  project_secrets --> projects
  project_secrets --> storage
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class projects both;
  class namespaces both;
  class quotas be;
  class project_secrets both;
  class cluster_registry ext;
  class members ext;
  class storage ext;
```

## 11. Apps, Charts & Extensions

Catalog v2, chart install, UI extensions, rancher-managed charts. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  catalog["Catalog v2: repositories, charts & apps"]
  system_charts["Rancher-managed system charts"]
  ui_extensions["UI extensions (plugins)"]
  app_charts_feat["Chart-driven integrations (Monitoring, Logging, Istio, Gatekeeper…)"]
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  settings(["Global settings"])
  catalog --> cluster_registry
  system_charts --> catalog
  system_charts --> settings
  ui_extensions --> catalog
  app_charts_feat --> catalog
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class catalog both;
  class system_charts be;
  class ui_extensions both;
  class app_charts_feat both;
  class cluster_registry ext;
  class settings ext;
```

## 12. Continuous Delivery (Fleet)

GitRepos, HelmOps, bundles, workspaces, policy. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  fleet_gitrepo["Fleet GitRepos"]
  fleet_helmop["Fleet HelmOps"]
  fleet_clusters["Fleet clusters, groups & registration"]
  fleet_workspaces["Fleet workspaces, bundles & policy"]
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  fleet_gitrepo --> fleet_workspaces
  fleet_helmop --> fleet_workspaces
  fleet_clusters --> cluster_registry
  fleet_workspaces --> cluster_registry
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class fleet_gitrepo both;
  class fleet_helmop both;
  class fleet_clusters both;
  class fleet_workspaces both;
  class cluster_registry ext;
```

## 13. Observability & Security Add-ons

Monitoring, logging, Istio, Gatekeeper, compliance/CIS, NeuVector, Longhorn, backup/restore. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  monitoring["Monitoring (Prometheus/Grafana/Alertmanager)"]
  logging["Logging (Banzai/Logging operator)"]
  istio["Istio"]
  gatekeeper["OPA Gatekeeper"]
  compliance["Compliance / CIS scans"]
  backup_restore["Rancher backup & restore"]
  neuvector_longhorn["NeuVector & Longhorn integrations"]
  cert_manager_ext["Cert-manager extension"]
  catalog(["Catalog v2: repositories, charts & apps"])
  ui_extensions(["UI extensions (plugins)"])
  monitoring --> catalog
  logging --> catalog
  istio --> catalog
  gatekeeper --> catalog
  compliance --> catalog
  backup_restore --> catalog
  neuvector_longhorn --> catalog
  cert_manager_ext --> ui_extensions
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class monitoring both;
  class logging both;
  class istio both;
  class gatekeeper both;
  class compliance both;
  class backup_restore both;
  class neuvector_longhorn be;
  class cert_manager_ext ui;
  class catalog ext;
  class ui_extensions ext;
```

## 14. APIs & Developer Interfaces

Steve, Norman (v3), v3-public, ext.cattle.io, VAI, kubectl shell, CLI, kubeconfig. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  shell_terminals["Kubectl shell, node shell, pod shell & SSH"]
  steve_api["Steve API (/v1) & schemas"]
  vai["VAI (SQL-backed cache) / server-side pagination"]
  norman_api["Norman API (/v3) & v3-public"]
  ext_api["Extension API server (ext.cattle.io)"]
  kubeconfig["Kubeconfig generation & download"]
  cli["Rancher CLI & downloads"]
  cluster_proxy(["Cluster/k8s proxy, meta proxy & remotedialer proxy"])
  cluster_registry(["Cluster registry (management & provisioning clusters)"])
  login(["Login / logout / first login"])
  settings(["Global settings"])
  tokens(["API tokens & kubeconfig tokens"])
  shell_terminals --> cluster_registry
  shell_terminals --> cluster_proxy
  steve_api --> login
  vai --> steve_api
  norman_api --> login
  ext_api --> tokens
  kubeconfig --> tokens
  cli --> settings
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class shell_terminals be;
  class steve_api both;
  class vai be;
  class norman_api be;
  class ext_api both;
  class kubeconfig both;
  class cli be;
  class cluster_proxy ext;
  class cluster_registry ext;
  class login ext;
  class settings ext;
  class tokens ext;
```

## 15. Prime & Enterprise

SCC registration, AppCo, Prime-only UI, telemetry. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  scc["SUSE Customer Center registration (Prime)"]
  appco["SUSE Application Collection (AppCo)"]
  telemetry["Telemetry"]
  metrics["Rancher server metrics"]
  fleet_helmop(["Fleet HelmOps"])
  settings(["Global settings"])
  scc --> settings
  appco --> fleet_helmop
  telemetry --> settings
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class scc both;
  class appco be;
  class telemetry none;
  class metrics none;
  class fleet_helmop ext;
  class settings ext;
```

## 16. Install, Upgrade & Distribution

Helm chart, images/airgap, rancher upgrade, build and packaging. Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.

```mermaid
flowchart LR
  helm_install["Rancher Helm chart install & HA"]
  images_airgap["System images, airgap & image lists"]
  packaging["Packaging, build & release tooling"]
  rancher_upgrade["Rancher server upgrade & migrations"]
  bootstrap(["Server bootstrap & default data"])
  registries(["Cluster registries & system default registry"])
  helm_install --> bootstrap
  images_airgap --> registries
  rancher_upgrade --> helm_install
  classDef both fill:#c8e6c9,stroke:#2e7d32;
  classDef be fill:#bbdefb,stroke:#1565c0;
  classDef ui fill:#ffe0b2,stroke:#ef6c00;
  classDef none fill:#ffcdd2,stroke:#c62828;
  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;
  class helm_install be;
  class images_airgap be;
  class packaging none;
  class rancher_upgrade be;
  class bootstrap ext;
  class registries ext;
```

## 17. Feature flags → features

```mermaid
flowchart LR
  FL_aggregated_roletemplates{{"aggregated-roletemplates"}}
  FL_aggregated_roletemplates --> role_templates["Cluster / project role templates"]
  FL_audit_log_username{{"audit-log-username"}}
  FL_audit_log_username --> audit["Audit logging"]
  FL_clean_stale_secrets{{"clean-stale-secrets"}}
  FL_clean_stale_secrets --> impersonation["Impersonation & user-context API access"]
  FL_cluster_agent_scheduling_customization{{"cluster-agent-scheduling-customization"}}
  FL_cluster_agent_scheduling_customization --> agents["Cluster agent, tunnels & agent upgrade"]
  FL_cluster_shell{{"cluster-shell"}}
  FL_cluster_shell --> shell_terminals["Kubectl shell, node shell, pod shell & SSH"]
  FL_continuous_delivery{{"continuous-delivery"}}
  FL_continuous_delivery --> fleet_gitrepo["Fleet GitRepos"]
  FL_continuous_delivery --> fleet_helmop["Fleet HelmOps"]
  FL_fleet{{"fleet"}}
  FL_fleet --> system_charts["Rancher-managed system charts"]
  FL_fleet --> fleet_gitrepo["Fleet GitRepos"]
  FL_harvester{{"harvester"}}
  FL_harvester --> harvester["Harvester integration"]
  FL_harvester_baremetal_container_workload{{"harvester-baremetal-container-workload"}}
  FL_harvester_baremetal_container_workload --> harvester["Harvester integration"]
  FL_hide_local_auth_provider{{"hide-local-auth-provider"}}
  FL_hide_local_auth_provider --> authprov_config["Auth provider configuration & lifecycle"]
  FL_imported_day_2_ops{{"imported-day-2-ops"}}
  FL_imported_day_2_ops --> import["Import existing clusters"]
  FL_istio_virtual_service_ui{{"istio-virtual-service-ui"}}
  FL_istio_virtual_service_ui --> istio["Istio"]
  FL_legacy{{"legacy"}}
  FL_legacy --> cluster_templates["Cluster templates & RKE1 / legacy"]
  FL_managed_system_upgrade_controller{{"managed-system-upgrade-controller"}}
  FL_managed_system_upgrade_controller --> k8s_upgrade["Kubernetes upgrades & upgrade strategy"]
  FL_multi_cluster_management_agent{{"multi-cluster-management-agent"}}
  FL_multi_cluster_management_agent --> agents["Cluster agent, tunnels & agent upgrade"]
  FL_node_shell{{"node-shell"}}
  FL_node_shell --> shell_terminals["Kubectl shell, node shell, pod shell & SSH"]
  FL_oidc_provider{{"oidc-provider"}}
  FL_oidc_provider --> rancher_oidc["Rancher as OIDC provider"]
  FL_pod_shell{{"pod-shell"}}
  FL_pod_shell --> shell_terminals["Kubectl shell, node shell, pod shell & SSH"]
  FL_provisioningprebootstrap{{"provisioningprebootstrap"}}
  FL_provisioningprebootstrap --> prov_capr["RKE2 / K3s provisioning engine (CAPR, planner)"]
  FL_provisioningv2{{"provisioningv2"}}
  FL_provisioningv2 --> prov_capr["RKE2 / K3s provisioning engine (CAPR, planner)"]
  FL_provisioningv2_fleet_workspace_back_population{{"provisioningv2-fleet-workspace-back-population"}}
  FL_provisioningv2_fleet_workspace_back_population --> fleet_workspaces["Fleet workspaces, bundles & policy"]
  FL_rke2{{"rke2"}}
  FL_rke2 --> prov_capr["RKE2 / K3s provisioning engine (CAPR, planner)"]
  FL_token_hashing{{"token-hashing"}}
  FL_token_hashing --> tokens["API tokens & kubeconfig tokens"]
  FL_turtles{{"turtles"}}
  FL_turtles --> turtles["Cluster API (Turtles) & CAPI clusters"]
  FL_turtles --> system_charts["Rancher-managed system charts"]
  FL_ui_configurable_dashboards{{"ui-configurable-dashboards"}}
  FL_ui_configurable_dashboards --> monitoring["Monitoring (Prometheus/Grafana/Alertmanager)"]
  FL_uiextension{{"uiextension"}}
  FL_uiextension --> ui_extensions["UI extensions (plugins)"]
  FL_v2prov_etcd_snapshot_backpopulate{{"v2prov-etcd-snapshot-backpopulate"}}
  FL_v2prov_etcd_snapshot_backpopulate --> etcd_snapshots["Etcd snapshots & restore"]
  FL_v3_public{{"v3-public"}}
  FL_v3_public --> login["Login / logout / first login"]
  FL_v3_public --> norman_api["Norman API (/v3) & v3-public"]
```

## 18. Core request flows

### Login and API access

```mermaid
sequenceDiagram
  participant B as Browser (dashboard)
  participant R as Rancher (auth + steve/norman)
  participant P as Auth provider (LDAP/SAML/OIDC/OAuth)
  B->>R: GET /v3-public/authProviders
  B->>R: POST login (local) or redirect to IdP
  R->>P: authenticate, fetch principals/groups
  P-->>R: identity
  R-->>B: session token (v3 token / ext token)
  B->>R: /v1 (steve) and /v3 (norman) with token
  R->>R: RBAC (GlobalRole, RTB, impersonation)
```

### Provision a downstream cluster

```mermaid
sequenceDiagram
  participant U as User (UI)
  participant R as Rancher controllers
  participant M as Machine or host (node driver, custom)
  participant A as system-agent / cluster-agent
  U->>R: create provisioning.cattle.io Cluster (+ cloud credential)
  R->>M: machine provisioning (rke-machine) or join command
  M->>R: bootstrap / plan secret request
  R->>A: plans (install RKE2/K3s, etc.)
  A-->>R: plan applied, node registered
  R->>R: cluster agent, fleet and RBAC deployed, status Active
```
