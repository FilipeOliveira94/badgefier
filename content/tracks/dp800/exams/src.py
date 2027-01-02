# Shared source URLs for this track's exams (public Microsoft Learn pages, checked 2026-12).
L = "https://learn.microsoft.com/en-us/"
S = L + "sql/"
T = S + "t-sql/"
F = T + "functions/"
ST = T + "statements/"
R = S + "relational-databases/"
AZ = L + "azure/azure-sql/database/"
DAB = L + "azure/data-api-builder/"
V = "?view=sql-server-ver17"

# Tables and objects
CTABLE = ST + "create-table-transact-sql" + V
CSI = R + "indexes/columnstore-indexes-overview" + V
FILTIX = R + "indexes/create-filtered-indexes" + V
IXGUIDE = R + "sql-server-index-design-guide" + V
TEMPORAL = R + "tables/temporal/get-started" + V
TEMPQ = R + "tables/temporal/query-data" + V
LEDGER = R + "security/ledger/ledger-overview" + V
LEDGERAPP = R + "security/ledger/ledger-append-only-ledger-tables" + V
GRAPH = R + "graphs/sql-graph-overview" + V
GRAPHARCH = R + "graphs/sql-graph-architecture" + V
MATCH = T + "queries/match-sql-graph" + V
INMEM = R + "in-memory-oltp/introduction-to-memory-optimized-tables" + V
EXTTABLE = ST + "create-external-table-transact-sql" + V
JSONTYPE = T + "data-types/json-data-type" + V
JSONIX = ST + "create-json-index-transact-sql" + V
JSONIDX = R + "json/index-json-data" + V
JSONDATA = R + "json/json-data-sql-server" + V
PKFK = R + "tables/primary-and-foreign-key-constraints" + V
UQCK = R + "tables/unique-constraints-and-check-constraints" + V
SEQ = R + "sequence-numbers/sequence-numbers" + V
CSEQ = ST + "create-sequence-transact-sql" + V
PART = R + "partitions/partitioned-tables-and-indexes" + V
PFUNC = ST + "create-partition-function-transact-sql" + V

# Programmability
CVIEW = ST + "create-view-transact-sql" + V
IXVIEW = R + "views/create-indexed-views" + V
CFUNC = ST + "create-function-transact-sql" + V
UDF = R + "user-defined-functions/create-user-defined-functions-database-engine" + V
INLINE = R + "user-defined-functions/scalar-udf-inlining" + V
CPROC = ST + "create-procedure-transact-sql" + V
CTRIG = ST + "create-trigger-transact-sql" + V
DMLTRIG = R + "triggers/dml-triggers" + V
OUTPUT = T + "queries/output-clause-transact-sql" + V
SUBQ = R + "performance/subqueries" + V

# Advanced T-SQL
CTE = T + "queries/with-common-table-expression-transact-sql" + V
OVER = T + "queries/select-over-clause-transact-sql" + V
WINDOW = T + "queries/select-window-transact-sql" + V
LAG = F + "lag-transact-sql" + V
NTILE = F + "ntile-transact-sql" + V
JSONFN = F + "json-functions-transact-sql" + V
JOBJ = F + "json-object-transact-sql" + V
JARR = F + "json-array-transact-sql" + V
JARRAGG = F + "json-arrayagg-transact-sql" + V
JOBJAGG = F + "json-objectagg-transact-sql" + V
JCONT = F + "json-contains-transact-sql" + V
JVAL = F + "json-value-transact-sql" + V
JQUERY = F + "json-query-transact-sql" + V
OPENJSON = F + "openjson-transact-sql" + V
JPATH = F + "json-path-exists-transact-sql" + V
JMOD = F + "json-modify-transact-sql" + V
FORJSON = R + "json/format-query-results-as-json-with-for-json-sql-server" + V
REGEX = F + "regular-expressions-functions-transact-sql" + V
RLIKE = F + "regexp-like-transact-sql" + V
RREPL = F + "regexp-replace-transact-sql" + V
RSUBSTR = F + "regexp-substr-transact-sql" + V
RINSTR = F + "regexp-instr-transact-sql" + V
RCOUNT = F + "regexp-count-transact-sql" + V
RMATCH = F + "regexp-matches-transact-sql" + V
RSPLIT = F + "regexp-split-to-table-transact-sql" + V
FUZZY = R + "fuzzy-string-match/overview" + V
EDIT = F + "edit-distance-transact-sql" + V
EDITSIM = F + "edit-distance-similarity-transact-sql" + V
JWD = F + "jaro-winkler-distance-transact-sql" + V
JWS = F + "jaro-winkler-similarity-transact-sql" + V
TRY = T + "language-elements/try-catch-transact-sql" + V
THROW = T + "language-elements/throw-transact-sql" + V
XSTATE = F + "xact-state-transact-sql" + V
XABORT = ST + "set-xact-abort-transact-sql" + V

# AI-assisted tools
GHC = S + "tools/visual-studio-code-extensions/github-copilot/overview" + V
GHCI = S + "tools/visual-studio-code-extensions/github-copilot/custom-instructions" + V
GHAGENT = S + "tools/visual-studio-code-extensions/github-copilot/agent-mode" + V
GHHOW = S + "tools/visual-studio-code-extensions/github-copilot/how-it-works" + V
GHLIM = S + "tools/visual-studio-code-extensions/github-copilot/limitations-and-known-issues" + V
SSMSCI = L + "ssms/github-copilot/custom-instructions"
FCOP = L + "fabric/database/sql/copilot-sql-database"
FCOPEN = L + "fabric/fundamentals/copilot-enable-fabric"
FCOPADM = L + "fabric/admin/service-admin-portal-copilot"
MCP = DAB + "mcp/overview"
MCPSTDIO = DAB + "mcp/stdio-transport"
MCPAUTH = DAB + "mcp/how-to-configure-authentication"
GQLMCP = L + "fabric/data-engineering/api-graphql-local-model-context-protocol"
FAIAPP = L + "fabric/database/sql/use-case-ai-application"

# Security
AE = R + "security/encryption/always-encrypted-database-engine" + V
AEENC = R + "security/encryption/always-encrypted-enclaves" + V
CLE = R + "security/encryption/encrypt-a-column-of-data" + V
TDE = R + "security/encryption/transparent-data-encryption" + V
DDM = R + "security/dynamic-data-masking" + V
DDMAZ = AZ + "dynamic-data-masking-overview"
RLS = R + "security/row-level-security" + V
SECPOL = ST + "create-security-policy-transact-sql" + V
SESSCTX = F + "session-context-transact-sql" + V
GRANTOBJ = ST + "grant-object-permissions-transact-sql" + V
PERMS = R + "security/permissions-database-engine" + V
CUSER = ST + "create-user-transact-sql" + V
ENTRA = AZ + "authentication-aad-overview"
PWLESS = AZ + "azure-sql-passwordless-migration"
UAMI = AZ + "authentication-azure-ad-user-assigned-managed-identity"
AUDIT = AZ + "auditing-overview"
SQLAUDIT = R + "security/auditing/sql-server-audit-database-engine" + V
DSC = ST + "create-database-scoped-credential-transact-sql" + V
SECOV = AZ + "security-overview"
DABENT = DAB + "configuration/entities"
DABRT = DAB + "configuration/runtime"
DABCFG = DAB + "configuration/"

# Performance
ISO = ST + "set-transaction-isolation-level-transact-sql" + V
LOCKG = R + "sql-server-transaction-locking-and-row-versioning-guide" + V
OPTLOCK = R + "performance/optimized-locking" + V
ADR = R + "accelerated-database-recovery-concepts" + V
HINTS = T + "queries/hints-transact-sql-table" + V
PLANS = R + "performance/execution-plans" + V
APLAN = R + "performance/display-an-actual-execution-plan" + V
DMREQ = R + "system-dynamic-management-objects/sys-dm-exec-requests-transact-sql" + V
DMQS = R + "system-dynamic-management-objects/sys-dm-exec-query-stats-transact-sql" + V
DMLOCKS = R + "system-dynamic-management-objects/sys-dm-tran-locks-transact-sql" + V
QS = R + "performance/monitoring-performance-by-using-the-query-store" + V
QSSCEN = R + "performance/query-store-usage-scenarios" + V
QSHINT = R + "performance/query-store-hints" + V
QSBP = R + "performance/best-practice-with-the-query-store" + V
QPI = AZ + "query-performance-insight-use"
DEADLOCK = R + "sql-server-deadlocks-guide" + V
AZDL = AZ + "analyze-prevent-deadlocks"
BLOCK = AZ + "understand-resolve-blocking"
DBSCOPED = ST + "alter-database-scoped-configuration-transact-sql" + V
AUTOTUNE = AZ + "automatic-tuning-overview"
SERVERLESS = AZ + "serverless-tier-overview"
READSCALE = AZ + "read-scale-out"
DMVMON = AZ + "monitoring-with-dmvs"

# CI/CD
PROJ = S + "tools/sql-database-projects/sql-database-projects" + V
PROJGS = S + "tools/sql-database-projects/get-started" + V
PROJCONV = S + "tools/sql-database-projects/howto/convert-original-sql-project" + V
PROJAUTO = S + "tools/sql-database-projects/sql-projects-automation" + V
PREPOST = S + "tools/sql-database-projects/concepts/pre-post-deployment-scripts" + V
SQLCMDV = S + "tools/sql-database-projects/concepts/sqlcmd-variables" + V
PUBPROF = S + "tools/sql-database-projects/concepts/publish-profiles" + V
SCMP = S + "tools/sql-database-projects/concepts/schema-comparison" + V
DBREF = S + "tools/sql-database-projects/concepts/database-references" + V
TPLAT = S + "tools/sql-database-projects/concepts/target-platform" + V
CODEAN = S + "tools/sql-database-projects/concepts/sql-code-analysis/sql-code-analysis" + V
GITTUT = S + "tools/sql-database-projects/tutorials/store-database-schema-git" + V
FROMDB = S + "tools/sql-database-projects/tutorials/start-from-existing-database" + V
UNITTEST = S + "ssdt/creating-and-defining-sql-server-unit-tests" + V
DRIFT = S + "tools/sqlpackage/sqlpackage-deploy-drift-report" + V
SQLPUB = S + "tools/sqlpackage/sqlpackage-publish" + V
SQLPIPE = S + "tools/sqlpackage/sqlpackage-pipelines" + V
FSRC = L + "fabric/database/sql/source-control"
DACTASK = L + "azure/devops/pipelines/tasks/reference/sql-azure-dacpac-deployment-v1"
ADOENV = L + "azure/devops/pipelines/process/environments"
ADOSQL = L + "azure/devops/pipelines/targets/azure-sqldb"
ADOCOND = L + "azure/devops/pipelines/process/conditions"
ADOPROT = L + "azure/devops/pipelines/library/add-resource-protection"

# Integration
DABOV = DAB + "overview"
DABREST = DAB + "rest"
DABPAGE = DAB + "concept/api/pagination"
DABGQL = DAB + "concept/graphql/overview"
DABINIT = DAB + "command-line/dab-init"
DABADD = DAB + "command-line/dab-add"
DABAUTO = DAB + "configuration/autoentities"
DABDOCKER = DAB + "how-to/run-container"
DABQS = DAB + "quickstart/basic-sql"
AZMON = AZ + "monitoring-sql-database-azure-monitor"
CES = R + "track-changes/change-event-streaming/overview" + V
CESCFG = R + "track-changes/change-event-streaming/configure" + V
CESFAQ = R + "track-changes/change-event-streaming/frequently-asked-questions-faq" + V
CDC = R + "track-changes/about-change-data-capture-sql-server" + V
CT = R + "track-changes/about-change-tracking-sql-server" + V
FUNCSQL = L + "azure/azure-functions/functions-bindings-azure-sql-trigger"
LOGICSQL = L + "azure/connectors/connectors-create-api-sqlazure"

# Models and embeddings
EXTMODEL = ST + "create-external-model-transact-sql" + V
ALTMODEL = ST + "alter-external-model-transact-sql" + V
EMB = F + "ai-generate-embeddings-transact-sql" + V
CHUNKS = F + "ai-generate-chunks-transact-sql" + V
AIFN = F + "ai-functions-transact-sql" + V
INTEL = S + "sql-server/ai/artificial-intelligence-intelligent-applications" + V
AZINTEL = AZ + "ai-artificial-intelligence-intelligent-applications"
TRNEMB = L + "training/modules/design-implement-models-embeddings-with-sql/"
TRNSRCH = L + "training/modules/design-implement-intelligent-search-with-sql/"
TRNRAG = L + "training/modules/design-implement-rag-with-sql/"

# Search
VECTORS = S + "sql-server/ai/vectors" + V
VTYPE = T + "data-types/vector-data-type" + V
VFN = F + "vector-functions-transact-sql" + V
VDIST = F + "vector-distance-transact-sql" + V
VNORM = F + "vector-norm-transact-sql" + V
VNORMZ = F + "vector-normalize-transact-sql" + V
VPROP = F + "vectorproperty-transact-sql" + V
VSEARCH = F + "vector-search-transact-sql" + V
VINDEX = ST + "create-vector-index-transact-sql" + V
FTQ = R + "search/query-with-full-text-search" + V
FTGS = R + "search/get-started-with-full-text-search" + V
FTIX = R + "search/create-and-manage-full-text-indexes" + V
CTT = R + "system-functions/containstable-transact-sql" + V
FTT = R + "system-functions/freetexttable-transact-sql" + V
HYBRID = L + "azure/search/hybrid-search-overview"
HYBRANK = L + "azure/search/hybrid-search-ranking"
RAGRET = L + "azure/architecture/ai-ml/guide/rag/rag-information-retrieval"

# RAG
REST = R + "system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql" + V
SPEXEC = R + "system-stored-procedures/sp-executesql-transact-sql" + V
TRUNC = ST + "truncate-table-transact-sql" + V
EDGECON = R + "tables/graph-edge-constraints" + V
TEMPRET = R + "tables/temporal/manage-retention" + V

# Added in the wave 4 source review (pages opened 2026-12)
TRN = L + "training/modules/"
EMBEVAL = TRN + "design-implement-models-embeddings-with-sql/02-understand-evaluate-models-sql-database-workloads"
EMBDESIGN = TRN + "design-implement-models-embeddings-with-sql/04-design-embeddings-sql-database-workloads"
EMBMAINT = TRN + "design-implement-models-embeddings-with-sql/05-generate-maintain-embeddings-sql-database-workloads"
RAGUSE = TRN + "design-implement-rag-with-sql/2-identify-rag-use-cases-architecture"
RAGCTX = TRN + "design-implement-rag-with-sql/3-prepare-retrieval-context-augmentation"
RAGPROMPT = TRN + "design-implement-rag-with-sql/4-augment-prompts-database-context"
RAGRESP = TRN + "design-implement-rag-with-sql/5-generate-process-rag-responses"
HYBUNIT = TRN + "design-implement-intelligent-search-with-sql/06-implement-hybrid-search-ranking"
RAGEMB = L + "azure/architecture/ai-ml/guide/rag/rag-generate-embeddings"
RAGENRICH = L + "azure/architecture/ai-ml/guide/rag/rag-enrichment-phase"
AOAICHAT = L + "rest/api/microsoft-foundry/azureopenai/chat?view=rest-microsoft-foundry-v1"
GHOIDC = L + "azure/developer/github/connect-from-azure-openid-connect"
ADOBRANCH = L + "azure/devops/repos/git/branch-policies"
DABAUTHZ = DAB + "concept/security/authorization-overview"
DABAKV = DAB + "concept/config/akv-function"
DABCACHE = DAB + "concept/cache/level-1"
DABGQLPAGE = DAB + "keywords/after-graphql"
MCPVSC = DAB + "mcp/quickstart-visual-studio-code"
